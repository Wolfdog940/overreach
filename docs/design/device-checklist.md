# Short iPhone device checks

Issue authors can add a `Device check` section using the exact format below. Keep each action a single task, describe an observable result in plain language, and assign whole minutes. The generator includes open issues in number order and stops before exceeding ten minutes.

```markdown
## Device check
- Action: <one action>. | Observe: <one visible or measurable result>. | Minutes: <positive whole number>
```

Generate a checklist from issue JSON (the GitHub Issues API response or a synthetic fixture):

```powershell
gh issue list --state open --json number,title,body --limit 1000 | Out-File -Encoding utf8 issues.json
py -3 scripts/device-checklist.py issues.json
```

The check is a short sampling aid, not a substitute for the full accessibility pass. Report the build and device setup, and omit personal and health records.

## Ready to paste into #11

```markdown
## Device check
- Action: Re-sign with Sideloadly using the same bundle ID. | Observe: Confirm the existing SwiftData workout is still present. | Minutes: 2
- Action: Confirm a current backup exists outside the app, then delete and reinstall. | Observe: Confirm the app starts empty and the external backup restores the workout. | Minutes: 3
- Action: Sign the app with a personal Apple team and open Health access. | Observe: Confirm signing succeeds and Health access is available where the account permits it. | Minutes: 2
```

## Ready to paste into #21

```markdown
## Device check
- Action: Complete a first working set with one hand while the numeric keyboard and rest timer are active. | Observe: Record elapsed time, taps, wrong turns and hesitation; note whether controls remain reachable. | Minutes: 4
```

## Ready to paste into #90

```markdown
Use the real-device before/after procedure and observation fields in [#21](https://github.com/droidsam1/overreach/issues/21). Use the [repeatable checklist](https://github.com/droidsam1/overreach/blob/main/docs/design/device-checklist.md) for a short device check; record build and device configuration and omit personal or health records.
```
