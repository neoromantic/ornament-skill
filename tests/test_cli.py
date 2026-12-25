"""Offline test for the CLI entry point: a command that needs no API key."""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "scripts" / "ornament.py"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k != "ORNAMENT_API_KEY"}
    return subprocess.run(
        [sys.executable, str(CLI), *args], capture_output=True, text=True, env=env, timeout=30, check=False
    )


class CliTest(unittest.TestCase):
    def test_onboard_needs_no_key(self):
        result = run_cli("onboard")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("https://pro.ornament.health/", result.stdout)
        self.assertIn("auth set", result.stdout)


if __name__ == "__main__":
    unittest.main()
