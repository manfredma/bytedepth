"""共用子进程、输出策略及文件操作，不编排部署。"""

from contextlib import ExitStack
import hashlib
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile


class ToolError(Exception):
    def __init__(self, message, status=1):
        super().__init__(message)
        self.status = status if 0 < status < 126 else 1


def warning_lines(text):
    return [line for line in text.splitlines() if re.search(r"(^|[^a-z])warn(?:ing)?([^a-z]|$)", line, re.IGNORECASE)]


def capture(args, cwd, env=None, *, warning_policy=None):
    warning_policy = warning_policy or warning_lines
    result = subprocess.run(args, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise ToolError(f"{args[0]} failed: {result.stderr.strip()}", result.returncode)
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
        if warning_policy(result.stderr):
            raise ToolError("Unallowlisted WARN or WARNING in captured command stderr")
    return result.stdout


def redact(text, secrets):
    for secret in secrets:
        if secret:
            text = text.replace(secret, "[REDACTED]")
    return text


def stop_child(child):
    # 自有进程组可能在会话首进程退出后继续运行；必须始终发送信号，
    # 即使 poll()/wait() 已报告首进程退出。
    try:
        os.killpg(child.pid, signal.SIGTERM)
    except ProcessLookupError:
        child.wait()
        return
    try:
        child.wait(timeout=5)
    except subprocess.TimeoutExpired:
        pass
    finally:
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        child.wait()


def run(args, cwd, env=None, log=None, secrets=(), warnings=False, *, warning_policy=None):
    """流式读取子进程；退出或日志错误立即失败，不执行 Shell 字符串。"""
    if isinstance(args, (str, bytes)):
        raise TypeError("Command arguments must be an array")
    warning_policy = warning_policy or warning_lines
    blocked = []
    with ExitStack() as stack:
        output = stack.enter_context(Path(log).open("w")) if log is not None else None
        child = subprocess.Popen(
            args, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True
        )
        stack.callback(child.stdout.close)
        try:
            for line in child.stdout:
                if warnings:
                    blocked.extend(warning_policy(line))
                safe = redact(line, secrets)
                print(safe, end="", flush=True)
                if output:
                    output.write(safe)
                    output.flush()
            status = child.wait()
        except BaseException:
            stop_child(child)
            raise
        if status:
            stop_child(child)
            raise ToolError(f"{args[0]} exited with status {status}", status)
        if blocked:
            stop_child(child)
            raise ToolError("Unallowlisted WARN or WARNING in command output")


def atomic_write(path, data, mode=None):
    path = Path(path)
    if path.is_symlink():
        raise ToolError(f"Refusing to replace symlink: {path}")
    if mode is None:
        mode = path.stat().st_mode & 0o777 if path.exists() else 0o600
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as output:
            output.write(data.encode() if isinstance(data, str) else data)
            output.flush()
            os.fsync(output.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def digest(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


class DirectoryLock:
    """移动输入通过 mkdir 实现跨进程互斥；中断后保留所有权记录。"""

    def __init__(self, path):
        self.path = Path(path)

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.path.mkdir()
        except FileExistsError:
            raise ToolError(
                f"Inputs are in use: {self.path}; inspect the owning processes before removing a stale lock"
            ) from None
        return self

    def __exit__(self, kind, value, traceback):
        if kind is None or issubclass(kind, Exception):
            self.path.rmdir()
