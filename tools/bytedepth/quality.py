"""本地质量操作；Host 执行不属于此模块职责。"""

import os
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace

from . import ROOT
from .process import ToolError, capture, run


def java_home():
    from tools.project_format import quality as shared
    return shared.java_home(capture_command=capture)


def engineering_tests(root):
    from .__main__ import test
    test(root)


def coverage(root=ROOT):
    from tools.project_format import quality as shared
    root = Path(root)
    base = os.environ.get("COVERAGE_BASE_REF") or capture(["git", "describe", "--tags", "--abbrev=0"], root).strip()
    return shared.coverage(
        root,
        base_ref=base,
        capture_command=capture,
        run_command=run,
        java_home_provider=java_home,
        extra_maven_args=("-Dsort.skip=true",),
    )


def quality(root=ROOT):
    from . import evidence, formatting, release
    root = Path(root)
    release.check(root)
    run(["npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund"], root, warnings=True)
    formatting.format_files(root, "all", check=True)
    engineering_tests(root)
    run([sys.executable, "-m", "tools.project_format", "test"], root, warnings=True)
    for name in ("target/annotation-unit-evidence", "coverage"):
        shutil.rmtree(root / name, ignore_errors=False) if (root / name).exists() else None
    context = root / ".superpowers/quality/annotation-unit/run.json"
    evidence.begin(context)
    environment = dict(os.environ, JAVA_HOME=java_home())
    wrapper = str(root / "mvnw")
    run([wrapper, "clean", "install", "-DskipTests", "-Dsort.skip=true"], root, env=environment, warnings=True)
    run([wrapper, "test", "-Dsort.skip=true"], root, env=environment, warnings=True)
    coverage(root)
    run(["npm", "test"], root, warnings=True)
    run(["npm", "run", "lint"], root, warnings=True)
    evidence.verify(SimpleNamespace(vitest=root / "target/annotation-unit-evidence/vitest.json", surefire_root=root, coverage=root / "coverage/coverage-final.json", cases=root / "scripts/test-fixtures/annotation/unit-cases.json", run_context=context, seal=context.with_name("seal.json"), record_seal=True))
    evidence.mutations(root)
    from . import mobile
    mobile.quality(root)
    tests = sorted(root.glob("apps/mobile/tools/tests/*.test.mjs"))
    if not tests:
        raise ToolError("No mobile engineering tests discovered")
    run(["node", "--test", *map(str, tests)], root, warnings=True)
    run(["git", "diff", "--check"], root)
