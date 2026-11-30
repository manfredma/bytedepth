"""模板维护的格式化实现的 ByteDepth 适配器。"""

from tools.project_format import formatting as shared
from tools.project_format.formatting import EXTENSIONS, SHFMT_HASHES, SHFMT_VERSION, ToolError, ignored, shfmt_binary

from . import process, quality


def collect(root, scope, paths=()):
    return shared.collect(root, scope, paths, capture_command=process.capture)


def format_files(root, scope, paths=(), check=False):
    return shared.format_files(
        root,
        scope,
        paths,
        check,
        capture_command=process.capture,
        run_command=process.run,
        java_home_provider=quality.java_home,
    )
