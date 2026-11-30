"""阻止未解决的模板更新冲突通过质量检查。"""

import os
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from tools.project_format.formatting import EXTENSIONS


class TemplateUpdateTests(unittest.TestCase):
    def test_no_conflict_markers_or_rejected_patches(self):
        root = Path(__file__).resolve().parents[2]
        violations = []
        text_extensions = EXTENSIONS | {".py", ".xml", ".toml", ".properties"}
        generated_directories = {".git", ".venv", "__pycache__", "node_modules", ".expo"}
        namespace = {"m": "http://maven.apache.org/POM/4.0.0"}
        pom = ET.parse(root / "pom.xml")
        modules = [node.text for node in pom.findall("m:modules/m:module", namespace)]
        build_outputs = {root / "target", *(root / module / "target" for module in modules)}
        for directory, names, filenames in os.walk(root, followlinks=False):
            current = Path(directory)
            names[:] = [
                name
                for name in names
                if name not in generated_directories
                and current / name not in build_outputs
                and not (current / name).is_symlink()
            ]
            for name in filenames:
                path = current / name
                if path.is_symlink():
                    continue
                if path.suffix == ".rej":
                    violations.append(str(path.relative_to(root)))
                elif path.suffix in text_extensions:
                    if any(line.startswith((b"<<<<<<< ", b">>>>>>> ")) for line in path.read_bytes().splitlines()):
                        violations.append(str(path.relative_to(root)))
        self.assertFalse(violations, f"Unresolved conflict markers or rejected patches: {violations}")


if __name__ == "__main__":
    unittest.main()
