"""项目告警策略及共享进程工具的兼容入口。"""

import re

from tools.project_format import process as shared
from tools.project_format.process import DirectoryLock, ToolError, atomic_write, digest, redact, stop_child

# TD-0007：既有 Jest/jsdom 工具依赖通知，不属于运行时告警。
NPM_DEPRECATIONS = {
    "npm warn deprecated inflight@1.0.6: This module is not supported, and leaks memory. Do not use it. Check out lru-cache if you want a good and tested way to coalesce async requests by a key value, which is much more comprehensive and powerful.",
    "npm warn deprecated whatwg-encoding@3.1.1: Use @exodus/bytes instead for a more spec-conformant and faster implementation",
    "npm warn deprecated glob@7.2.3: Glob versions prior to v9 are no longer supported",
}


def warning_lines(text):
    """TD-0006 允许列表，由本地命令与正式 Host 日志共用。"""
    blocked = []
    for number, line in enumerate(text.splitlines(), 1):
        if line in NPM_DEPRECATIONS:
            continue
        lower = line.lower()
        if not re.search(r"(^|[^a-z])warn(?:ing)?([^a-z]|$)", lower):
            continue
        javassist = re.search(r"^\[warning\].*org\.javassist:javassist:jar:3\.21\.0-ga(?:\s|$)", lower)
        random = re.search(r"warn [0-9]+ --- .*o\.a\.c\.util\.sessionidgeneratorbase\s*: creation of securerandom instance for session id generation using \[sha1prng\] took \[([1-9][0-9][0-9])\] milliseconds\.$", lower)
        if not javassist and not (random and random[1] != "100"):
            blocked.append(f"{number}:{line}")
    return blocked



def capture(args, cwd, env=None):
    return shared.capture(args, cwd, env=env, warning_policy=warning_lines)


def run(args, cwd, env=None, log=None, secrets=(), warnings=False):
    return shared.run(args, cwd, env=env, log=log, secrets=secrets, warnings=warnings, warning_policy=warning_lines)
