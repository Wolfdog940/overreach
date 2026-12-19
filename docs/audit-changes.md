# Code audit change report

## Summary

The standard audit examined workout persistence, daily readiness and backup recovery at
[`eb9515b9f5a5`](https://github.com/droidsam1/overreach/tree/eb9515b9f5a5592500510257bfc7b3c70e604b9d).
The main risk was writing over an existing backup without first establishing that it was safe to do so.
The branch protects unreadable files and backups created before the first workout. It adds regression
tests and updates the restore messages in English, Spanish and Galician. The on-disk format is unchanged.

Confidence is higher in the tested model behavior than in recovery across app launches. A new contributor
can follow the repository protocols and shared readiness rules. The production storage fallback is easy to
miss because the temporary store satisfies the same interface as durable storage.

## Maintainability

Paths and line numbers below refer to the audit baseline. The three change scenarios are design checks.

| Flow | Ownership and cost of a change | Smallest improvement |
| --- | --- | --- |
| A. Train | `WorkoutView:194` → `WorkoutModel.finish:1502` → `SwiftDataStore.save:125`. Changing completion rules also affects `HistoryModel:250` and `RecoveryProgressModel:520`. Saving, draft cleanup and the summary share one method. | Test the stored entries with `WorkoutModelTests` and verify their identity again after reopening the store. |
| B. Today | `TodayView:276` → `TodayModel.load:1132` → `TrainingRecordLoader` → `DailyAssessment:25` → `ReadinessRules`. The 2,271-line model coordinates many decisions. A new signal also needs a reason in `ContextToday:23`. | Keep thresholds in Analytics. Verify the same fixture in `TodayWeekTests` and the Assistant export. |
| C. Restore | `SettingsView:182` → `BackupModel.chooseFolder:113` → `RepositoryBackupService` → `BackupCodec.decode:141`. A new section affects encoding, restoration, overwrite checks and the restore offer. | Check each section independently in `BackupCodecTests` and exercise folder selection in `BackupModelTests`. |

History can read from the distant past when external strength records are present. Backup creation also
reads the entire history. These are scaling concerns. No device performance regression was measured.

## Findings

1. **High · high confidence · addressed in code.** At `Persistence/Backup.swift:59`, `backUp` discarded
   errors from `latestBackup`. A truncated file or newer format could be replaced. The codec rejection
   test could pass while the writer ignored the rejection. The new guard propagates errors and tests
   require the original bytes to survive both write paths.
2. **High · high confidence · addressed in code.** At `SettingsPresentation/BackupModel.swift:120,193`,
   selecting a folder with only routines could start an empty backup instead of offering restoration.
   The offer covers all exported categories. A populated folder is previewed before activation. A failed
   restore or a profile-only conflict leaves the new folder inactive. Merging existing records by ID can
   still replace local values.
3. **High · high confidence in the path · open.** At `App/Sources/AppContainer.swift:141`, a SwiftData
   startup failure selects `InMemoryStore` without a durable draft store. `WorkoutModel.swift:1540`
   can then report success for a temporary save. Expose degraded storage and prevent a misleading success
   state. The failing-repository test only covers a save that throws.
4. **Medium · high confidence in the write order · open.** At `Persistence/Backup.swift:83`, restore saves
   exercises, workouts and other data sequentially. A late failure can leave earlier writes committed.
   Test failure after the first write, then verify recovery and an idempotent retry.

## End-to-end coverage

The UI harness uses the app with an in-memory store and simulated system services
(`AppContainer+UITesting.swift:67`). The PR suite excludes visual baselines. The baseline CI step passed,
but individual method results and manual capture runs were not verified.

| Journey | Boundary reached | Missing evidence |
| --- | --- | --- |
| A · partial | `testAddExerciseToAnEmptySession` reaches Add set. Manual `testTrainStandardBaseline` reaches the saved summary and Today completion. | Same ID, sets and units in History after disk relaunch. |
| B · partial | Manual `testStandardBaseline` waits for `today.verdict` with fixture data. | Correct decision and explanation across screens. |
| C · no UI test located | `freshInstallIsOfferedTheLatestBackup` verifies one restored session in memory at integration level. | Folder picker, disk restore and relaunch. |
| D · no UI test located | `StrongCSVImporter.parse` and importer tests cover parsing. | Import twice through the UI and check History. |
| E · partial | Manual `testStandardBaseline` reaches AI plan with a seeded response. | Accept, replay and start the resulting workout. |
| F · partial | `testCreateKeyStepsStayOrderedAndReadableInBothAppearances` verifies instructions and reachable actions. | Permission changes, sync and deduplication. |
| G · partial | `testNextSessionLeadsOverPendingPlanningPromptsAtLargestTextSize` verifies order and Calendar. | Complete a planned session and inspect progress. |

Search covered `App/UITests` methods and helpers for backup, restore, Strong, import, finish, history,
sync and relaunch. D–G received inventory review only.

## Test quality

The sample covered twelve package tests across workout, readiness and backup behavior, plus nine UI
methods across behavioral and visual suites. Selection emphasized failure, replay and cross-layer gaps.
The following fault checks are static reasoning.

- `failedCommitKeepsTheDraftAvailableForAnotherLaunch` catches early draft deletion and requires exactly
  one session after retry. Recreating the model reuses a fake store.
- `shortSleepExplainsTheAmberLight` checks the reason and evidence for five hours. With sleep as the only
  input, 21,599 seconds is below six hours. At 21,600 and 21,601 the short-sleep reason is absent.
  A strict-to-inclusive comparison change would pass the five-hour test. Add exact boundary cases.
- `backUpThenRestoreIntoAFreshStore` compares sessions after two restores. It cannot catch writes made
  before a restore offer. New tests exercise the selected folder and an automatic backup attempt.

## Execution and limits

- **Baseline.** Windows checks for repository rules, file budgets and 2,478 translated strings passed.
  [CI run 50469565149](https://github.com/droidsam1/overreach/actions/runs/50469565149) passed Core on
  Linux and macOS, offline CLI, Kit, simulator build and UI steps. No per-method counts were available.
- **Branch.** Local repository rules, file budgets, 2,483 translations, changed-line length and whitespace
  checks passed. `py -3 scripts/check-local.py` exited 1 because Docker was unavailable. Swift, SwiftLint,
  Xcode and GitHub CLI were unavailable. The nine added tests have not run. Branch CI is pending.
  No live health services, real devices, scientific validation or branch protection settings were tested.

## Next actions

1. Run Core, Kit and simulator CI on the proposed head. Require all nine new tests to pass.
2. Force startup failure and verify temporary saves cannot appear durable. Then relaunch a disk-backed
   test installation and verify a completed workout appears exactly once.
3. Interrupt restoration after an early write. Verify the UI reports the partial state and retry converges
   to a single copy of each record.

## Pull request

| Field | Details |
| --- | --- |
| Target | [`droidsam1/overreach`](https://github.com/droidsam1/overreach) on `main` |
| Suggested title | `fix(backup): protect existing backups during folder selection and automatic writes` |
| Source branch | `fix/code-audit` |
| Status | Local only. Direct push was denied (HTTP 403). Publication requires a writable fork or upstream access. |
| PR link | Pending submission |

Open the PR in English after local checks. Link this report, record the PR URL here and verify CI on the final head.

## Changes in review order

The branch starts at `eb9515b9f5a5`. Review the commits below from oldest to newest.

| Commit | Subject | What changed and why | Verification |
| --- | --- | --- | --- |
| [`af111edb6d39`](https://github.com/droidsam1/overreach/commit/af111edb6d392d9ec08f92d7010d6e0343ad7875) | chore(git): keep the local audit prompt out of version control | Ignored only the root prompt. | `git check-ignore` passed. |
| [`4b51f134350b`](https://github.com/droidsam1/overreach/commit/4b51f134350bdf99de4b149e6f8f6773dd8752e3) | docs(audit): add a commit-by-commit change report | Added the tracked report. | Repository rules passed. |
| [`da062f52da61`](https://github.com/droidsam1/overreach/commit/da062f52da61f73f9e0b1558ec93c60e3ec45ae3) | docs(audit): record the pull request workflow | Added the target, publication status and review steps. | Checked the branch, commit references and repository rules. |
| [`c8e0b8b44636`](https://github.com/droidsam1/overreach/commit/c8e0b8b44636077be1d06a238ed78b4f6c226133) | fix(backup): preserve unreadable and newer backups | Finding 1. Persistence now distinguishes absence from read failure. Settings surfaces format errors. Added a write regression test and changelog entry. | Static checks passed. Kit execution pending. |
| [`361d4729a074`](https://github.com/droidsam1/overreach/commit/361d4729a074888eafa978fe7418e3741488228b) | fix(backup): protect data saved before the first workout | Finding 2. Updated Domain, Persistence, Settings, localization and changelog. Added four tests for personal data and restore behavior. | Static checks passed. Core and Kit execution pending. |
| [`d26f102a4ad2`](https://github.com/droidsam1/overreach/commit/d26f102a4ad20e39be5bcf2236a79e78b23173d8) | docs(audit): report findings and backup verification limits | Recorded findings and coverage. | Checked Git history. |
| [`5aba3b040723`](https://github.com/droidsam1/overreach/commit/5aba3b04072309c8dfae84a317b683dd3715d7cd) | refactor(backup): inspect folders without enabling writes | Added read-only folder preview to Domain, Persistence and test doubles. | Whitespace passed. Kit pending. |
| [`b10eaa95074e`](https://github.com/droidsam1/overreach/commit/b10eaa95074e808ccdaf3826512b576e79c5c889) | fix(backup): activate selected folders only after recovery succeeds | Addressed review findings on folder selection, conflicts and retry. | Localization and budgets passed. Three more tests pending. |
| [`189dec9a9371`](https://github.com/droidsam1/overreach/commit/189dec9a937146242b4ab663e3492cc546e553cb) | docs(audit): record recovery review changes | Updated evidence. | Compared with Git. |
| [`e933dab60e0a`](https://github.com/droidsam1/overreach/commit/e933dab60e0a344ebcc500a31c03d75fc6d22947) | fix(backup): retain the selected folder through alert dismissal | Separated dismissal from cancellation. Preserved unrelated backups after conflicts. | Static checks passed. Integration tests pending. |
| This report | docs(audit): update restore test coverage | Recorded the final review changes. | Verified commit list. |
