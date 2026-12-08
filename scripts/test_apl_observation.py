import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/project-management/scripts/observe_session.py"


class ObserveSessionTests(unittest.TestCase):
    def invoke(self, output, command, session="test-1"):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--project", "pilot", "--work-item", "lot-1",
             "--session", session, "--output", str(output), "--", *command],
            capture_output=True, text=True, check=False,
        )

    def test_elapsed_without_content_or_effort_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "record.json"
            result = self.invoke(out, [sys.executable, "-c", "import time; time.sleep(0.03); print('PRIVATE_TEST_MARKER')"])
            self.assertEqual(result.returncode, 0)
            raw = out.read_text(encoding="utf-8")
            self.assertNotIn("PRIVATE_TEST_MARKER", raw)
            data = json.loads(raw)
            self.assertEqual(data["outcome"], "process_exited")
            self.assertGreaterEqual(data["sessionElapsedSeconds"], 0.03)
            self.assertIsNone(data["agentActiveSeconds"])
            self.assertIsNone(data["inputTokens"])
            self.assertIsNone(data["cost"])
            self.assertIsNotNone(data["endUtc"])

    def test_failed_process_is_not_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "record.json"
            result = self.invoke(out, [sys.executable, "-c", "raise SystemExit(7)"])
            self.assertEqual(result.returncode, 7)
            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(data["outcome"], "process_failed")
            self.assertEqual(data["processExitCode"], 7)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "record.json"
            out.write_text("existing", encoding="utf-8")
            result = self.invoke(out, [sys.executable, "-c", "print('must not launch')"])
            self.assertEqual(result.returncode, 2)
            self.assertEqual(out.read_text(encoding="utf-8"), "existing")
            self.assertNotIn("must not launch", result.stdout)

    def test_invalid_identifier(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "record.json"
            result = self.invoke(out, [sys.executable, "-c", "pass"], session="../bad")
            self.assertEqual(result.returncode, 2)
            self.assertFalse(out.exists())

    def test_launch_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "record.json"
            result = self.invoke(out, [str(Path(tmp) / "missing-executable")])
            self.assertEqual(result.returncode, 127)
            self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["outcome"], "launch_failed")


if __name__ == "__main__":
    unittest.main()
