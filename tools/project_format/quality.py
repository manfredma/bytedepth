import os
from pathlib import Path
import re

from .process import ToolError, capture


def java_home(*, capture_command=None):
    capture_command = capture_command or capture
    root = Path(__file__).resolve().parents[2]
    candidates = [os.environ.get("JAVA_HOME_25_X64"), os.environ.get("JAVA_HOME")]
    if Path("/usr/libexec/java_home").is_file():
        candidates.append(capture_command(["/usr/libexec/java_home", "-v", "25"], root).strip())
    for candidate in filter(None, candidates):
        executable = Path(candidate) / "bin/java"
        if executable.is_file() and re.search(
            r"(?:openjdk|java) 25(?:[.\s]|$)", capture_command([str(executable), "--version"], root)
        ):
            return str(candidate)
    raise ToolError("Java 25 is required; set JAVA_HOME_25_X64 or JAVA_HOME")


def coverage(
    root, *, base_ref=None, capture_command=None, run_command=None, java_home_provider=None, extra_maven_args=()
):
    """校验变更 Java 类的跨模块合并覆盖率。"""
    import fnmatch
    import subprocess
    import xml.etree.ElementTree as ET

    from .process import run

    capture_command = capture_command or capture
    run_command = run_command or run
    java_home_provider = java_home_provider or java_home
    root = Path(root).resolve()
    namespace = {"m": "http://maven.apache.org/POM/4.0.0"}
    pom = ET.parse(root / "pom.xml")
    modules = [node.text for node in pom.findall("m:modules/m:module", namespace)]
    module_paths = {module for module in modules if (root / module / "src/main/java").is_dir()}
    includes = os.environ.get("COVERAGE_INCLUDES")
    changed = []
    if includes:
        changed_modules = sorted(module_paths)
    else:
        base = base_ref or os.environ.get("COVERAGE_BASE_REF")
        if not base:
            result = subprocess.run(
                ["git", "describe", "--tags", "--abbrev=0"], cwd=root, capture_output=True, text=True
            )
            if result.returncode == 0:
                base = result.stdout.strip()
        if not base:
            raise ToolError("Coverage requires a Git tag or COVERAGE_BASE_REF pointing to a verified baseline")
        capture_command(["git", "rev-parse", "--verify", f"{base}^{{commit}}"], root)
        paths = set()
        for args in (
            ["diff", "--name-only", "--diff-filter=ACMR", "-z", f"{base}...HEAD", "--"],
            ["diff", "--name-only", "--diff-filter=ACMR", "-z", "--"],
            ["diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z", "--"],
            ["ls-files", "--others", "--exclude-standard", "-z"],
        ):
            paths.update(capture_command(["git", *args], root).split("\0"))
        changed = sorted(
            path
            for path in paths
            if path.endswith(".java") and "/src/main/java/" in path and path.split("/", 1)[0] in module_paths
        )
        if not changed:
            print(f"No changed production Java classes since {base}; no changed coverage to verify.")
            return
        changed_modules = sorted({path.split("/", 1)[0] for path in changed})
        includes = ",".join(path.split("/src/main/java/", 1)[1][:-5] + "*" for path in changed)
    environment = dict(os.environ, JAVA_HOME=java_home_provider())
    wrapper = str(root / "mvnw")
    print(f"Coverage includes: {includes}")
    run_command([wrapper, "clean", "install", "-DskipTests", *extra_maven_args], root, env=environment, warnings=True)
    run_command(
        [
            wrapper,
            "verify",
            "-Pchanged-coverage",
            f"-Dcoverage.includes={includes}",
            "-Dcoverage.check.skip=true",
            *extra_maven_args,
        ],
        root,
        env=environment,
        warnings=True,
    )
    data_file = root / next(module for module in modules if module.endswith("-start")) / "target/jacoco-merged.exec"
    if not data_file.is_file() or not data_file.stat().st_size:
        raise ToolError("Merged JaCoCo execution data is missing or empty")
    if changed:
        for source in changed:
            module, relative = source.split("/src/main/java/", 1)
            class_file = root / module / "target/classes" / (relative[:-5] + ".class")
            if not class_file.is_file():
                raise ToolError(f"Changed source has no matching compiled class: {source}")
    else:
        patterns = includes.split(",")
        class_files = (
            path.relative_to(root / module / "target/classes").as_posix()
            for module in changed_modules
            for path in (root / module / "target/classes").rglob("*.class")
        )
        if not any(fnmatch.fnmatch(path, pattern) for path in class_files for pattern in patterns):
            raise ToolError("Coverage includes did not match any compiled classes")
    for module in changed_modules:
        run_command(
            [
                wrapper,
                "-pl",
                module,
                "-Pchanged-coverage",
                f"-Dcoverage.includes={includes}",
                "-Dcoverage.check.skip=false",
                "jacoco:check@check-changed-classes",
            ],
            root,
            env=environment,
            warnings=True,
        )
