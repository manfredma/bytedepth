import contextlib
import io
import unittest
from unittest.mock import patch

from tools.project_format import __main__ as cli


class UpdateChecks(unittest.TestCase):
    def test_incompatible_git_stops_before_copier_runs(self):
        with (
            patch.object(cli.sys, "argv", ["project_format", "update", "--vcs-ref", "v1.0.1"]),
            patch.object(cli, "capture"),
            patch.object(cli.subprocess, "run") as probe,
            patch.object(cli, "run") as execute,
            contextlib.redirect_stderr(io.StringIO()) as errors,
        ):
            probe.return_value.returncode = 129
            self.assertEqual(cli.main(), 1)
        execute.assert_not_called()
        self.assertIn("select a compatible Git", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
