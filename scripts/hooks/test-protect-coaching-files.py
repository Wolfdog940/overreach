#!/usr/bin/env python3
"""Exercise the local PreToolUse contract without executing any proposed command."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().with_name("protect-coaching-files.py")
ROOT = HOOK.parents[2]
MANIFEST = "scripts/fixtures/coaching-benchmark/manifest.json"


class ProtectionTests(unittest.TestCase):
    def check(self, tool, denied, *, cwd=ROOT, **inputs):
        event = {"cwd": str(cwd), "tool_name": tool, "tool_input": inputs}
        result = subprocess.run([sys.executable, HOOK], input=json.dumps(event), text=True, capture_output=True)
        self.assertEqual(result.returncode, 2 if denied else 0, (inputs, result.stderr))
        if denied:
            self.assertIn("manifest.json", result.stderr)
        else:
            self.assertEqual(result.stderr, "")

    def test_edit_targets(self):
        self.check("Edit", True, file_path=str(ROOT / MANIFEST))
        self.check("Write", True, file_path="./" + MANIFEST)
        self.check("MultiEdit", True, cwd=ROOT / "scripts", file_path="../" + MANIFEST)
        self.check("Write", False, file_path="manifest.json")
        self.check("Read", False, file_path=MANIFEST)

    def test_direct_writes(self):
        for command in [
            f'echo x >"{MANIFEST}"', f"cat >> {MANIFEST} <<'EOF'\nx\nEOF",
            f"echo x | tee -a '{MANIFEST}'", f"cp -f new.json {MANIFEST}",
            f"mv {MANIFEST} other.json", f"sed -i '' 's/a/b/' {MANIFEST}",
            f"pwd && rm -- {MANIFEST}", f"touch {MANIFEST}",
        ]:
            with self.subTest(command=command):
                self.check("Bash", True, command=command)

    def test_reads_and_unrelated_writes(self):
        for command in [
            f"cat {MANIFEST} > copy", f"cp {MANIFEST} copy", f"sed -n '1p' {MANIFEST}",
            f"echo 'rm {MANIFEST}'", f"wc -l < {MANIFEST}", "echo ok > manifest.json",
        ]:
            with self.subTest(command=command):
                self.check("Bash", False, command=command)


if __name__ == "__main__":
    unittest.main()
