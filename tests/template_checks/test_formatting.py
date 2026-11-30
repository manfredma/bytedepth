"""验证格式化范围与文件系统边界。"""

from pathlib import Path
import tempfile
import unittest

from tools.project_format import formatting


class FormattingScopeTests(unittest.TestCase):
    def test_collect_skips_generated_directories_and_includes_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / ".prettierignore").write_text("target/\n")
            source = root / "app" / "example.json"
            generated = root / "target" / "example.json"
            for path in (source, generated):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("{}")
            self.assertEqual(formatting.collect(root, "all"), [source])
            self.assertEqual(formatting.collect(root, "paths", [generated]), [])

    def test_rejects_project_alias_leaving_project(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory).resolve()
            external = Path(outside).resolve() / "outside.json"
            external.write_text("{}")
            link = root / "external"
            link.symlink_to(external.parent, target_is_directory=True)
            with self.assertRaises(formatting.ToolError):
                formatting.collect(root, "paths", [link / external.name])


if __name__ == "__main__":
    unittest.main()
