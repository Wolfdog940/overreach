# Overreach audit

## Latest changes · 20 December 2026

**#11 · Backup recovery** · Local branch `fix/code-audit` · No push or merge.

- A failed restore now protects the same file across restarts. A successful retry through the file picker
  also re-enables manual backups. Only the file fingerprint is saved with the folder bookmark.
- If SwiftData cannot open, Settings warns that changes are temporary. Users can export them manually.
  The app leaves the backup folder untouched and disables restore.
- Added tests for reopening the folder, retrying a restore and exporting from temporary storage.
  A restore can still stop partway through. Verify recovery after a real app restart on iPhone.

**Checks** · 37 tooling tests passed. Repository rules, 2,484 translations, line lengths and Swift syntax
checks passed. File sizes passed against the branch before this fix. The comparison with `origin/main`
flags older budgets for GarminService, HistoryModel and TodayModel. Swift tests and the simulator could
not run on this Windows machine without Docker or Xcode.

## Original audit · 19 December 2026

Reviewed workout saving, daily recommendations, backup recovery, code organization and end-to-end
test coverage. Checked **94 open issues** against [main at 4fa829a](https://github.com/droidsam1/overreach/tree/4fa829a2981c7f258f72c81cebf4167e72fc2df6).

## What changed

| Issues | Changes | Still needed |
| --- | --- | --- |
| #11, #840 | Protected unreadable and newer backups, preserved file confirmation and blocked writes after restore conflicts. A changed backup requires fresh confirmation. Added a legacy restore test. | Run SwiftData tests and verify reinstall on iPhone. |
| #837–#839, #841–#842 | Added accessibility tests, manual simulator captures, a ten-minute checklist and a results form. | Run the matrix, review captures and post the checklist. |
| #763, #769, #773–#778 | Added optional coaching evaluation, delivery metrics and local checks for staged changes and generated files. | Get approval for the paid benchmark. |
| #843 | Proposed how to record recommendation outcomes. | Owner decision before enabling recording. |

**Verification** — 45 focused Python tests and 37 agent-tool tests passed. Repository, localization and
file-size checks passed. Docker and Xcode were unavailable, so Swift and iPhone flows remain unverified.

**PR** — GitHub denied the original push (HTTP 403). No issues were closed.

<details>
<summary>All 94 issues · 9 implemented locally, 7 partial, 9 already on main, 69 pending</summary>

| Status | Issues | Reason |
| --- | --- | --- |
| Implemented locally | [#769](https://github.com/droidsam1/overreach/issues/769), [#773](https://github.com/droidsam1/overreach/issues/773), [#774](https://github.com/droidsam1/overreach/issues/774), [#775](https://github.com/droidsam1/overreach/issues/775), [#776](https://github.com/droidsam1/overreach/issues/776), [#777](https://github.com/droidsam1/overreach/issues/777), [#778](https://github.com/droidsam1/overreach/issues/778), [#842](https://github.com/droidsam1/overreach/issues/842), [#843](https://github.com/droidsam1/overreach/issues/843) | Metrics, repository checks, reporting form and proposed outcome design. |
| Partially addressed | [#11](https://github.com/droidsam1/overreach/issues/11), [#763](https://github.com/droidsam1/overreach/issues/763), [#837](https://github.com/droidsam1/overreach/issues/837), [#838](https://github.com/droidsam1/overreach/issues/838), [#839](https://github.com/droidsam1/overreach/issues/839), [#840](https://github.com/droidsam1/overreach/issues/840), [#841](https://github.com/droidsam1/overreach/issues/841) | Restore and simulator tests, capture review, live issue updates and approved evaluation remain. |
| Already on main | [#380](https://github.com/droidsam1/overreach/issues/380), [#500](https://github.com/droidsam1/overreach/issues/500), [#506](https://github.com/droidsam1/overreach/issues/506), [#540](https://github.com/droidsam1/overreach/issues/540), [#556](https://github.com/droidsam1/overreach/issues/556), [#557](https://github.com/droidsam1/overreach/issues/557), [#587](https://github.com/droidsam1/overreach/issues/587), [#672](https://github.com/droidsam1/overreach/issues/672), [#761](https://github.com/droidsam1/overreach/issues/761) | Existing implementations found. Check remaining acceptance criteria before closing. |
| External validation | [#21](https://github.com/droidsam1/overreach/issues/21), [#22](https://github.com/droidsam1/overreach/issues/22), [#90](https://github.com/droidsam1/overreach/issues/90), [#247](https://github.com/droidsam1/overreach/issues/247), [#349](https://github.com/droidsam1/overreach/issues/349), [#384](https://github.com/droidsam1/overreach/issues/384), [#501](https://github.com/droidsam1/overreach/issues/501), [#520](https://github.com/droidsam1/overreach/issues/520), [#537](https://github.com/droidsam1/overreach/issues/537), [#592](https://github.com/droidsam1/overreach/issues/592), [#625](https://github.com/droidsam1/overreach/issues/625), [#660](https://github.com/droidsam1/overreach/issues/660) | Needs an iPhone, signing, suitable data or owner approval. |
| Tracking | [#472](https://github.com/droidsam1/overreach/issues/472), [#576](https://github.com/droidsam1/overreach/issues/576), [#656](https://github.com/droidsam1/overreach/issues/656), [#724](https://github.com/droidsam1/overreach/issues/724), [#765](https://github.com/droidsam1/overreach/issues/765), [#766](https://github.com/droidsam1/overreach/issues/766), [#767](https://github.com/droidsam1/overreach/issues/767), [#768](https://github.com/droidsam1/overreach/issues/768), [#805](https://github.com/droidsam1/overreach/issues/805), [#836](https://github.com/droidsam1/overreach/issues/836) | Parent issues stay open. |
| Other PRs | [#779](https://github.com/droidsam1/overreach/issues/779), [#808](https://github.com/droidsam1/overreach/issues/808) | Claimed by PRs #832 and #822. |
| Diagnostics | [#725](https://github.com/droidsam1/overreach/issues/725), [#726](https://github.com/droidsam1/overreach/issues/726), [#727](https://github.com/droidsam1/overreach/issues/727), [#728](https://github.com/droidsam1/overreach/issues/728), [#729](https://github.com/droidsam1/overreach/issues/729), [#730](https://github.com/droidsam1/overreach/issues/730), [#731](https://github.com/droidsam1/overreach/issues/731), [#732](https://github.com/droidsam1/overreach/issues/732), [#733](https://github.com/droidsam1/overreach/issues/733), [#734](https://github.com/droidsam1/overreach/issues/734), [#735](https://github.com/droidsam1/overreach/issues/735), [#736](https://github.com/droidsam1/overreach/issues/736), [#737](https://github.com/droidsam1/overreach/issues/737), [#738](https://github.com/droidsam1/overreach/issues/738) | Await the decision on #724. |
| Metrics and coaching | [#770](https://github.com/droidsam1/overreach/issues/770), [#771](https://github.com/droidsam1/overreach/issues/771), [#772](https://github.com/droidsam1/overreach/issues/772), [#780](https://github.com/droidsam1/overreach/issues/780), [#781](https://github.com/droidsam1/overreach/issues/781), [#782](https://github.com/droidsam1/overreach/issues/782), [#783](https://github.com/droidsam1/overreach/issues/783), [#784](https://github.com/droidsam1/overreach/issues/784), [#785](https://github.com/droidsam1/overreach/issues/785), [#786](https://github.com/droidsam1/overreach/issues/786), [#787](https://github.com/droidsam1/overreach/issues/787), [#788](https://github.com/droidsam1/overreach/issues/788), [#789](https://github.com/droidsam1/overreach/issues/789), [#790](https://github.com/droidsam1/overreach/issues/790), [#791](https://github.com/droidsam1/overreach/issues/791), [#792](https://github.com/droidsam1/overreach/issues/792), [#793](https://github.com/droidsam1/overreach/issues/793), [#794](https://github.com/droidsam1/overreach/issues/794), [#850](https://github.com/droidsam1/overreach/issues/850) | Await attribution, case approval, scores or budget. |
| Code organization | [#809](https://github.com/droidsam1/overreach/issues/809), [#810](https://github.com/droidsam1/overreach/issues/810), [#811](https://github.com/droidsam1/overreach/issues/811), [#812](https://github.com/droidsam1/overreach/issues/812), [#813](https://github.com/droidsam1/overreach/issues/813), [#814](https://github.com/droidsam1/overreach/issues/814), [#815](https://github.com/droidsam1/overreach/issues/815), [#816](https://github.com/droidsam1/overreach/issues/816), [#817](https://github.com/droidsam1/overreach/issues/817), [#818](https://github.com/droidsam1/overreach/issues/818) | Ordered refactors depend on #808. |
| Recording and replay | [#844](https://github.com/droidsam1/overreach/issues/844), [#845](https://github.com/droidsam1/overreach/issues/845) | Decide the recording default before storing outcomes or replaying them. |

</details>

<details>
<summary>Commit history · oldest first</summary>

| Commit | Change |
| --- | --- |
| [`af111edb`](https://github.com/droidsam1/overreach/commit/af111edb6d392d9ec08f92d7010d6e0343ad7875) | chore(git): keep the local audit prompt out of version control |
| [`4b51f134`](https://github.com/droidsam1/overreach/commit/4b51f134350bdf99de4b149e6f8f6773dd8752e3) | docs(audit): add a commit-by-commit change report |
| [`da062f52`](https://github.com/droidsam1/overreach/commit/da062f52da61f73f9e0b1558ec93c60e3ec45ae3) | docs(audit): record the pull request workflow |
| [`c8e0b8b4`](https://github.com/droidsam1/overreach/commit/c8e0b8b44636077be1d06a238ed78b4f6c226133) | fix(backup): preserve unreadable and newer backups |
| [`361d4729`](https://github.com/droidsam1/overreach/commit/361d4729a074888eafa978fe7418e3741488228b) | fix(backup): protect data saved before the first workout |
| [`d26f102a`](https://github.com/droidsam1/overreach/commit/d26f102a4ad20e39be5bcf2236a79e78b23173d8) | docs(audit): report findings and backup verification limits |
| [`5aba3b04`](https://github.com/droidsam1/overreach/commit/5aba3b04072309c8dfae84a317b683dd3715d7cd) | refactor(backup): inspect folders without enabling writes |
| [`b10eaa95`](https://github.com/droidsam1/overreach/commit/b10eaa95074e808ccdaf3826512b576e79c5c889) | fix(backup): activate selected folders only after recovery succeeds |
| [`189dec9a`](https://github.com/droidsam1/overreach/commit/189dec9a937146242b4ab663e3492cc546e553cb) | docs(audit): record recovery review changes |
| [`e933dab6`](https://github.com/droidsam1/overreach/commit/e933dab60e0a344ebcc500a31c03d75fc6d22947) | fix(backup): retain the selected folder through alert dismissal |
| [`01b714e3`](https://github.com/droidsam1/overreach/commit/01b714e39d9add6909af96fe3019ef994bfe4d1e) | docs(audit): update restore test coverage |
| [`a77ae424`](https://github.com/droidsam1/overreach/commit/a77ae42430700ac001b6f3bfbe212497e8dc893c) | chore(audit): sync upstream workflow and coaching changes |
| [`25550581`](https://github.com/droidsam1/overreach/commit/25550581cef7053cb1c2fe27c11aa7de0ef4571f) | test(backup): restore the frozen v1 snapshot through SwiftData (#840) |
| [`b23a8889`](https://github.com/droidsam1/overreach/commit/b23a8889e863df56bbf11d4dc80cd66e0827ad77) | test(ui): audit seeded iPhone screens and attach each state (#837) |
| [`7e66b621`](https://github.com/droidsam1/overreach/commit/7e66b621936c63ef54742c805f47c19fa45debd1) | ci(ui): collect manual device checks and document capture review (#838) |
| [`26c8deb5`](https://github.com/droidsam1/overreach/commit/26c8deb59f0c253b4a8699acafd0c0a4b006a77f) | docs(adr): propose versioned workout recommendation outcomes (#843) |
| [`1116b3ab`](https://github.com/droidsam1/overreach/commit/1116b3abc817ef4e81190e6fb338d050eb250855) | feat(coaching): add opt-in answer judge |
| [`7a9f0ebb`](https://github.com/droidsam1/overreach/commit/7a9f0ebbaf9f06d95bc33b3d469422d0c62ea67a) | fix(coaching): specify judge response schema |
| [`89026b6c`](https://github.com/droidsam1/overreach/commit/89026b6c85aa07d1a8b74114c413f1ad92b96921) | chore(audit): sync revised tooling priorities |
| [`7deff44e`](https://github.com/droidsam1/overreach/commit/7deff44e2ee79cbdea868b9d3765f45d0342f622) | feat(tooling): generate short iPhone device checklist |
| [`13289698`](https://github.com/droidsam1/overreach/commit/13289698f96fd2ef7935cda4f16bb5c5c929cecf) | chore(github): add iPhone device check report form |
| [`3e8655e0`](https://github.com/droidsam1/overreach/commit/3e8655e0e3c699eaa3d86a0d36c20001c2b26cb0) | fix(tooling): make device checklist runnable and safe |
| [`c2ab855d`](https://github.com/droidsam1/overreach/commit/c2ab855d0653c35fa979898f8cf46bc8351c5199) | fix(tooling): align device checks with recovery steps |
| [`954b5b3b`](https://github.com/droidsam1/overreach/commit/954b5b3b9d62d422f74f88dda31b07b4fe3830e0) | feat(tooling): check staged repository rules in isolation (#775) |
| [`2745ce63`](https://github.com/droidsam1/overreach/commit/2745ce6355d9c5e698fb9c309afd0410dc6f3044) | feat(hooks): protect the coaching manifest before Claude edits (#773) |
| [`e40ed8a9`](https://github.com/droidsam1/overreach/commit/e40ed8a97b066bc87cb0383033c7b068a6fc9964) | fix(coaching): report unjudged runs with null rubric ratings (#763) |
| [`be868da3`](https://github.com/droidsam1/overreach/commit/be868da3a9029778d8c23970b0c4e50865d600b0) | fix(tooling): distinguish device setup from timed checks (#841) |
| [`78bb8b50`](https://github.com/droidsam1/overreach/commit/78bb8b500d6ed621a662decd0867e0b7d746d893) | feat(hooks): run fast offline checks on Claude Stop (#774) |
| [`e895c95d`](https://github.com/droidsam1/overreach/commit/e895c95d03cc532e5df016b93f8bfc29550a50e1) | feat(hooks): reuse repository checks in trusted Codex projects (#776) |
| [`452ce357`](https://github.com/droidsam1/overreach/commit/452ce3578dac94f8e7e4dd11e5f9cfd1d6672555) | feat(hooks): route coaching context edits through the generator (#777) |
| [`6580ccc2`](https://github.com/droidsam1/overreach/commit/6580ccc24904c0b4b13f421f44cb617cd7b341b6) | docs(agents): map repository hooks and activation (#778) |
| [`74cdf3c8`](https://github.com/droidsam1/overreach/commit/74cdf3c8b086b4c60e41f003c687c535cd76caab) | feat(tooling): collect merged PR delivery metrics with coverage |
| [`f52af9d3`](https://github.com/droidsam1/overreach/commit/f52af9d3f19b2f87daa3b2357c393a06296408ba) | fix(coaching): skip judge calls when no answer is available (#763) |
| [`7a2b77c7`](https://github.com/droidsam1/overreach/commit/7a2b77c79eba19b70c70f022cfd702dff2ef621c) | fix(backup): retain confirmed file bytes through dialog dismissal (#11) |
| [`7d2a152b`](https://github.com/droidsam1/overreach/commit/7d2a152b69c570c32a59f803b862b6f312ec2e99) | fix(backup): guard manual and automatic writes after restore conflicts (#11) |
| [`6d946e23`](https://github.com/droidsam1/overreach/commit/6d946e23088b92ae0b070c78b315eaa990e00d6e) | fix(hooks): distinguish quoted arguments and shell comments (#773) |
| [`74ab986f`](https://github.com/droidsam1/overreach/commit/74ab986ffa655794edf1b0702a1a43e660ebf7ef) | docs(backup): match the restore picker label in device checks (#841) |
| [`ca0b43e5`](https://github.com/droidsam1/overreach/commit/ca0b43e5dd2028bfe1593e6e64b2106121073d7e) | docs(audit): reconcile open issues and record verification by commit |
| [`2a14fcfb`](https://github.com/droidsam1/overreach/commit/2a14fcfba877b08f87631d0015386a3fa5a6d619) | fix(backup): protect failed restores across all backup callers (#11) |
| [`4296f538`](https://github.com/droidsam1/overreach/commit/4296f5387fc1f74598f7f0283bd1ae9954bb34b5) | fix(backup): ask again when a restore source changes (#11) |
| [`d0ba18dd`](https://github.com/droidsam1/overreach/commit/d0ba18dda79d6b41eb5b503144dc117582d2bfe9) | docs(audit): record shared backup guards and changed-source tests |
| [`1de039cc`](https://github.com/droidsam1/overreach/commit/1de039cc2d251a164881ae428eb02942c3e4fa97) | chore(audit): sync product validation priorities and refresh the issue register |
| [`c39742ee`](https://github.com/droidsam1/overreach/commit/c39742eecfe74d57019076accf303d18f8ced73f) | docs(audit): summarize coverage, fixes and open checks |
| [`cb5f6ab1`](https://github.com/droidsam1/overreach/commit/cb5f6ab13c26acc581e99962dc51b634c1937943) | fix(backup): protect failed restores across restarts and temporary storage (#11) |
| This report | docs(audit): record backup recovery changes and verification limits |

</details>
