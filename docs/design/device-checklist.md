# Short iPhone device checks

Issue authors can add a `Device check` section using the exact format below. Keep each action a single task, describe an observable result in plain language, and assign whole minutes. The generator includes open issues in number order and stops before exceeding ten minutes.

```markdown
## Device check
- Action: <one action>. | Observe: <one visible or measurable result>. | Minutes: <positive whole number>
```

Generate a checklist directly from open issues. This avoids shell-specific file encodings and also works when GitHub has not received the prepared issue sections yet:

```powershell
gh issue list --state open --json number,title,body --limit 1000 | py -3 scripts/device-checklist.py -
py -3 scripts/device-checklist.py scripts/fixtures/device-check-issues.json
```

The checked-in fixture is synthetic and disposable. Run data-retention steps only with synthetic test data. Before any deletion, create a backup outside the app and verify that the external file exists and is readable. Stop before removal if that check fails. Never use personal or health records for this check. The checklist is a short sampling aid, not a substitute for the full accessibility pass.

## Ready to paste into #11

```markdown
## Device check
- Action: Re-sign with Sideloadly using the same bundle ID and synthetic test data. | Observe: Confirm the seeded synthetic workout remains. | Minutes: 2
- Action: Verify an external backup of synthetic test data, then delete and reinstall the app and restore it. | Observe: Confirm the external file exists and is readable before deletion; stop if verification fails; confirm the seeded synthetic workout restores. | Minutes: 3
- Action: Sign the app with a personal Apple team and open Health access. | Observe: Confirm signing succeeds and Health access is available where the account permits it. | Minutes: 2
```

## Ready to paste into #21

```markdown
## Device check
- Action: With a synthetic routine, edit and complete the first set during rest, using one hand while the numeric keyboard is open. | Observe: Record elapsed time, taps, wrong turns, hesitations, whether the value is retained and intended set is completed, and whether controls are reachable. | Minutes: 3
```

Together the sample sections total ten minutes. Run the actual fixture through the generator before the issue sections are posted; its issue objects intentionally represent raw API entries with `pull_request: null`.

## Reporting additional steps

The report form has fixed status and note controls for the prepared #11 and #21 steps. Use its **Additional checklist steps** field for any extra steps, one per line, in this format:

```text
Origin: #90 | Step: Find the latest recovery period | Status: Pass | Note: Completed without a wrong turn.
```

Use `Pass`, `Fail`, or `Unsure / not run` for each step. Include the originating issue on every line and keep notes free of personal and health records.

## Ready to paste into #90

```markdown
Use the real-device before/after procedure and observation fields in [#21](https://github.com/droidsam1/overreach/issues/21). Use the [repeatable checklist](https://github.com/droidsam1/overreach/blob/main/docs/design/device-checklist.md) for a short device check; record build and device configuration and omit personal or health records.
```
