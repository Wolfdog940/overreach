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

### Issue follow-up

The [issue review](audit-issues.md) accounts for all 94 open issues at the follow-up snapshot.
Nine deliverables passed local checks. Seven have partial results, including the iPhone restore
check, accessibility matrix and coaching benchmark. Nine more had prior implementation on main.
The remaining 69 rely on device evidence, decisions, dependencies, other PRs or tracking work.

The follow-up preserves file confirmation across dialog dismissal and asks again if a folder
backup changes. The model and shared service protect a failed restore source in memory, including
automatic writes after workouts and check-ins. Relaunch and partial writes still need device tests.
The new CI workflow is manual. No new outcome recording is enabled.
The hook configurations apply in enabled, trusted clients. The Git pre-commit hook is optional.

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
- **Original backup changes.** Local repository rules, file budgets, 2,483 translations, changed-line length and whitespace
  checks passed. `py -3 scripts/check-local.py` exited 1 because Docker was unavailable. Swift, SwiftLint,
  Xcode and GitHub CLI were unavailable. The nine added tests have not run. Branch CI is pending.
  No live health services, real devices, scientific validation or branch protection settings were tested.

## Next actions

1. Run Core, Kit and simulator CI, including the original nine regressions, the three additional
   restore checks and the frozen backup test. Dispatch the device checks separately.
2. Force startup failure and verify temporary saves cannot appear durable. Then relaunch a disk-backed
   test installation and verify a completed workout appears exactly once.
3. Interrupt restoration after an early write. Verify the UI reports the partial state and retry converges
   to a single copy of each record.

## Pull request

| Field | Details |
| --- | --- |
| Target | [`droidsam1/overreach`](https://github.com/droidsam1/overreach) on `main` |
| Suggested title | `fix(backup): protect existing backups and verify restore paths` |
| Source branch | `fix/code-audit` |
| Status | Local only. Direct push was denied (HTTP 403). Publication requires a writable fork or upstream access. |
| PR link | Pending submission |

The local branch consolidates the audit. Submit focused PRs for backup recovery, device validation,
the outcome proposal, coaching, metrics and hooks. Link this report and record each URL and CI result
against its actual head. The merge commits below synchronize upstream work without changing earlier IDs.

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
| [`01b714e39d9a`](https://github.com/droidsam1/overreach/commit/01b714e39d9add6909af96fe3019ef994bfe4d1e) | docs(audit): update restore test coverage | Original restore review and verification limits. | Commit list checked. |
| [`a77ae4243070`](https://github.com/droidsam1/overreach/commit/a77ae42430700ac001b6f3bfbe212497e8dc893c) | chore(audit): sync upstream workflow and coaching changes | Brought CI and coaching tools through PR #847 into the audit branch. | Merge checked. |
| [`25550581cef7`](https://github.com/droidsam1/overreach/commit/25550581cef7053cb1c2fe27c11aa7de0ef4571f) | test(backup): restore the frozen v1 snapshot through SwiftData (#840) | Shared the frozen fixture between Core and Kit. Added repeat restore and export checks. | Fixture hash passed. Kit pending. |
| [`b23a8889e863`](https://github.com/droidsam1/overreach/commit/b23a8889e863df56bbf11d4dc80cd66e0827ad77) | test(ui): audit seeded iPhone screens and attach each state (#837) | Added seeded UI audits and kept them separate from default UI runs. | Shell syntax passed. Simulator pending. |
| [`7e66b621936c`](https://github.com/droidsam1/overreach/commit/7e66b621936c63ef54742c805f47c19fa45debd1) | ci(ui): collect manual device checks and document capture review (#838) | Added a manual four-job workflow and capture review guide for #839. | YAML and failure manifest passed. |
| [`26c8deb59f0c`](https://github.com/droidsam1/overreach/commit/26c8deb59f0c253b4a8699acafd0c0a4b006a77f) | docs(adr): propose versioned workout recommendation outcomes (#843) | Defined ownership, compatibility and replay denominators without enabling recording. | Repository checks passed. |
| [`1116b3abc817`](https://github.com/droidsam1/overreach/commit/1116b3abc817ef4e81190e6fb338d050eb250855) | feat(coaching): add opt-in answer judge | Added an optional coaching judge, fake client and publication instructions for #763. | Offline tests passed. Approval pending. |
| [`7a9f0ebbaf9f`](https://github.com/droidsam1/overreach/commit/7a9f0ebbaf9f06d95bc33b3d469422d0c62ea67a) | fix(coaching): specify judge response schema | Specified response fields, quotation checks and reporting for #763. | Synthetic fixtures passed. |
| [`89026b6c85aa`](https://github.com/droidsam1/overreach/commit/89026b6c85aa07d1a8b74114c413f1ad92b96921) | chore(audit): sync revised tooling priorities | Integrated the tooling queue from PR #851. | Merge checked. |
| [`7deff44e2ee7`](https://github.com/droidsam1/overreach/commit/7deff44e2ee79cbdea868b9d3765f45d0342f622) | feat(tooling): generate short iPhone device checklist | Generated a bounded list from issue sections for #841. | Synthetic checks passed. |
| [`13289698f96f`](https://github.com/droidsam1/overreach/commit/13289698f96fd2ef7935cda4f16bb5c5c929cecf) | chore(github): add iPhone device check report form | Added build, configuration, per-step outcome and note fields for #842. | YAML parsed. |
| [`3e8655e0e3c6`](https://github.com/droidsam1/overreach/commit/3e8655e0e3c699eaa3d86a0d36c20001c2b26cb0) | fix(tooling): make device checklist runnable and safe | Handled API objects, BOM input and extra report steps in #841 and #842. | Fixture tests passed. |
| [`c2ab855d0653`](https://github.com/droidsam1/overreach/commit/c2ab855d0653c35fa979898f8cf46bc8351c5199) | fix(tooling): align device checks with recovery steps | Aligned backup safety steps, install instructions and example responses for #11 and #21. | Checklist tests passed. |
| [`954b5b3b9d62`](https://github.com/droidsam1/overreach/commit/954b5b3b9d62d422f74f88dda31b07b4fe3830e0) | feat(tooling): check staged repository rules in isolation (#775) | Added optional staged validation, installation instructions and isolated Git tests. | Three tests passed. |
| [`2745ce6355d9`](https://github.com/droidsam1/overreach/commit/2745ce6355d9c5e698fb9c309afd0410dc6f3044) | feat(hooks): protect the coaching manifest before Claude edits (#773) | Added Claude edit checks and shared literal Bash target detection. | Synthetic events passed. |
| [`e40ed8a97b06`](https://github.com/droidsam1/overreach/commit/e40ed8a97b066bc87cb0383033c7b068a6fc9964) | fix(coaching): report unjudged runs with null rubric ratings (#763) | Fixed the report for the default runner’s null ratings. | Regression reproduced and passed. |
| [`be868da3a902`](https://github.com/droidsam1/overreach/commit/be868da3a9029778d8c23970b0c4e50865d600b0) | fix(tooling): distinguish device setup from timed checks (#841) | Labeled untimed prerequisites in the checklist and instructions. | Seven tests passed. |
| [`78bb8b500d6e`](https://github.com/droidsam1/overreach/commit/78bb8b500d6ed621a662decd0867e0b7d746d893) | feat(hooks): run fast offline checks on Claude Stop (#774) | Added fast local checks and a Stop retry guard. | Four tests passed. |
| [`e895c95d03cc`](https://github.com/droidsam1/overreach/commit/e895c95d03cc532e5df016b93f8bfc29550a50e1) | feat(hooks): reuse repository checks in trusted Codex projects (#776) | Added Codex patch, Bash and Stop adapters plus trust guidance. | Offline tests passed. |
| [`452ce3578dac`](https://github.com/droidsam1/overreach/commit/452ce3578dac94f8e7e4dd11e5f9cfd1d6672555) | feat(hooks): route coaching context edits through the generator (#777) | Guarded generated contexts in both clients and covered generator absence. | Hook tests passed. |
| [`6580ccc24904`](https://github.com/droidsam1/overreach/commit/6580ccc24904c0b4b13f421f44cb617cd7b341b6) | docs(agents): map repository hooks and activation (#778) | Linked local settings and installation from AGENTS.md. | Repository checks passed. |
| [`74cdf3c8b086`](https://github.com/droidsam1/overreach/commit/74cdf3c8b086b4c60e41f003c687c535cd76caab) | feat(tooling): collect merged PR delivery metrics with coverage | Added aggregate delivery metrics with explicit missing history for #769. | Ten mocked tests passed. |
| [`f52af9d3f19b`](https://github.com/droidsam1/overreach/commit/f52af9d3f19b2f87daa3b2357c393a06296408ba) | fix(coaching): skip judge calls when no answer is available (#763) | Skipped empty replies after provider failure in both scoring paths. | Regression reproduced. Eleven tests passed. |
| [`7a2b77c79eba`](https://github.com/droidsam1/overreach/commit/7a2b77c79eba19b70c70f022cfd702dff2ef621c) | fix(backup): retain confirmed file bytes through dialog dismissal (#11) | Preserved file data through SwiftUI dismissal. Explicit cancel and invalid replacement clear it. | Kit regression pending. |
| [`7d2a152b69c5`](https://github.com/droidsam1/overreach/commit/7d2a152b69c570c32a59f803b862b6f312ec2e99) | fix(backup): guard manual and automatic writes after restore conflicts (#11) | Applied the same write guard to both backup paths while a conflicting source is protected. | Kit regression pending. |
| [`6d946e23088b`](https://github.com/droidsam1/overreach/commit/6d946e23088b92ae0b070c78b315eaa990e00d6e) | fix(hooks): distinguish quoted arguments and shell comments (#773) | Kept comments from hiding following commands and quoted operators from blocking reads. | Six protection tests passed. |
| [`74ab986ffa65`](https://github.com/droidsam1/overreach/commit/74ab986ffa655794edf1b0702a1a43e660ebf7ef) | docs(backup): match the restore picker label in device checks (#841) | Matched the Settings picker across the device guide, form and sample. | Seven tests passed. |
| [`ca0b43e5dd20`](https://github.com/droidsam1/overreach/commit/ca0b43e5dd2028bfe1593e6e64b2106121073d7e) | docs(audit): reconcile open issues and record verification by commit | Updated the tracked report and issue register. | Checked against Git and the issue snapshot. |
| [`2a14fcfba877`](https://github.com/droidsam1/overreach/commit/2a14fcfba877b08f87631d0015386a3fa5a6d619) | fix(backup): protect failed restores across all backup callers (#11) | Protected the active document in Persistence. Covered direct service calls, another folder and retry. | Repository rules passed. Kit pending. |
| [`4296f5387fc1`](https://github.com/droidsam1/overreach/commit/4296f5387fc1f74598f7f0283bd1ae9954bb34b5) | fix(backup): ask again when a restore source changes (#11) | Compared the offered snapshot with the selected or launch backup before importing. | Budgets passed. Kit pending. |
| [`d0ba18dda79d`](https://github.com/droidsam1/overreach/commit/d0ba18dda79d6b41eb5b503144dc117582d2bfe9) | docs(audit): record shared backup guards and changed-source tests | Updated the scope, risks and commit ledger. | Reconciled with Git. |
| This report | chore(audit): sync product validation priorities and refresh the issue register | Integrated PR #846 and updated the open issue snapshot. | Verified the same 94 issue numbers and two remaining PR claims. |
