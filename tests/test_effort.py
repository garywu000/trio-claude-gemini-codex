import subprocess
import unittest
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "plugins/trio-claude-gemini-codex/skills/trio-claude-gemini-codex/scripts/_lib.sh"


def valid(value):
    return subprocess.run(["bash", "-c", '. "$1"; valid_effort "$2"', "_", str(LIB), value]).returncode == 0


class EffortTests(unittest.TestCase):
    def test_known_and_newer_levels_are_accepted(self):
        for value in ["", "none", "minimal", "low", "medium", "high", "xhigh", "max", "ultra", "persistent"]:
            self.assertTrue(valid(value), value)

    def test_values_that_could_break_the_codex_setting_are_rejected(self):
        for value in ['high"', "hi gh", "HIGH", "1high", "high;rm", "a" * 40, "high\nx"]:
            self.assertFalse(valid(value), repr(value))


if __name__ == "__main__":
    unittest.main()
