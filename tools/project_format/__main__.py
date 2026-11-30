import argparse
import os
import subprocess
from pathlib import Path
import sys
import unittest

from .formatting import format_files
from .process import ToolError, capture, run
from .quality import coverage, java_home


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    formatting = commands.add_parser("format")
    formatting.add_argument("--check", action="store_true")
    group = formatting.add_mutually_exclusive_group()
    group.add_argument("--all", action="store_const", const="all", dest="scope")
    group.add_argument("--changed", action="store_const", const="changed", dest="scope")
    formatting.add_argument("paths", nargs="*")
    commands.add_parser("quality")
    commands.add_parser("coverage")
    commands.add_parser("test")
    update = commands.add_parser("update")
    update.add_argument("--vcs-ref", required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    if args.command == "format" and bool(args.paths) == bool(args.scope):
        parser.error("choose paths, --all or --changed")
    try:
        if args.command == "format":
            format_files(root, args.scope or "paths", args.paths, args.check)
        elif args.command == "coverage":
            coverage(root)
        elif args.command == "update":
            capture(["git", "rev-parse", "--verify", "HEAD"], root)
            probe = subprocess.run(
                ["git", "diff-tree", "--inter-hunk-context=-1", "HEAD", "HEAD"],
                cwd=root,
                capture_output=True,
                text=True,
            )
            if probe.returncode:
                raise ToolError("Git does not support Copier's diff option; select a compatible Git on PATH")
            run(["copier", "update", "--defaults", "--vcs-ref", args.vcs_ref], root, warnings=True)
            run([sys.executable, "-m", "tools.project_format", "test"], root, warnings=True)
        elif args.command == "test":
            suite = unittest.defaultTestLoader.discover(str(root / "tests/template_checks"))
            if not suite.countTestCases():
                raise ToolError("No template checks discovered")
            if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
                raise ToolError("Template checks failed")
        else:
            run(["npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund"], root, warnings=True)
            format_files(root, "all", check=True)
            run([sys.executable, "-m", "tools.project_format", "test"], root, warnings=True)
            environment = dict(os.environ, JAVA_HOME=java_home())
            run([str(root / "mvnw"), "verify"], root, env=environment, warnings=True)
            coverage(root)
    except (ToolError, OSError, ValueError) as error:
        print(f"Refusing: {error}", file=sys.stderr)
        return getattr(error, "status", 1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
