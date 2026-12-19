#!/usr/bin/env python3
"""Offline contract checks for device-checklist.py."""

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("device-checklist.py")
SPEC = importlib.util.spec_from_file_location("device_checklist", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class DeviceChecklistTests(unittest.TestCase):
    def test_extracts_steps_sorts_issues_and_caps_at_ten_minutes(self):
        issues = [
            {"number": 21, "body": "## Device check\n- Action: Log a first set one-handed. | Observe: Record time and hesitation. | Minutes: 4"},
            {"number": 11, "body": "## Device check\n- Action: Re-sign with the same bundle ID. | Observe: Confirm the saved workout remains. | Minutes: 3\n- Action: Delete and reinstall. | Observe: Restore the external backup. | Minutes: 2"},
            {"number": 90, "body": "No device check"},
        ]
        self.assertEqual([row[0] for row in module.checklist(issues)], [11, 11, 21])
        self.assertEqual(sum(row[3] for row in module.checklist(issues)), 9)

    def test_skips_closed_and_pull_requests(self):
        issues = [
            {"number": 1, "state": "closed", "body": "## Device check\n- Action: A. | Observe: B. | Minutes: 1"},
            {"number": 2, "pull_request": {}, "body": "## Device check\n- Action: A. | Observe: B. | Minutes: 1"},
        ]
        self.assertEqual(module.checklist(issues), [])

    def test_rejects_malformed_action(self):
        with self.assertRaises(ValueError):
            module.checklist([{"number": 1, "body": "## Device check\n- Action: A. | Minutes: 2"}])


if __name__ == "__main__":
    unittest.main()
