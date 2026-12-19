# Open issue review

Reviewed 94 open issues on 2026-12-19 against [main at e37f78f](https://github.com/droidsam1/overreach/tree/e37f78fe0b49e564bcb29763629dc07dcb5bb6d2)
and the [priority list](priorities.md). The three open pull requests were excluded from the count.
Each issue appears in one status group. “Implemented” describes a local deliverable.
No issues were closed, edited or commented on. See the [audit report](audit-changes.md) for the original
scope and [commit history](audit-changes.md#changes-in-review-order).

| Status | Issues |
| --- | ---: |
| Implemented and checked locally | 9 |
| Partial progress on this branch | 7 |
| Prior implementation found on main | 9 |
| Device, evidence or release work | 12 |
| Tracking issues | 10 |
| Claimed by other pull requests | 2 |
| Waiting on dependencies or decisions | 45 |

## Implemented and checked locally

| Issue | Evidence and remaining work |
| --- | --- |
| [#769](https://github.com/droidsam1/overreach/issues/769) | The delivery metrics command separates missing histories from first-attempt CI, follow-up commits, claim time and fix share. Ten mocked API tests passed. No repository-wide measurement was published. |
| [#773](https://github.com/droidsam1/overreach/issues/773) | Claude Code checks direct manifest edits and supported Bash writes. Reads remain available. |
| [#774](https://github.com/droidsam1/overreach/issues/774) | The Stop check runs offline repository and line-ending checks once, with a retry guard. |
| [#775](https://github.com/droidsam1/overreach/issues/775) | The optional pre-commit hook tests a disposable checkout of the active index. Three tests cover staged and unstaged disagreement. It was not installed. |
| [#776](https://github.com/droidsam1/overreach/issues/776) | The Codex adapter handles patch targets, moves, supported Bash commands and Stop events. Synthetic events passed. |
| [#777](https://github.com/droidsam1/overreach/issues/777) | Both clients protect generated coaching contexts when the generator exists. Direct write, read and generator tests passed. |
| [#778](https://github.com/droidsam1/overreach/issues/778) | AGENTS.md links activation and scope to the [hook guide](../scripts/hooks/README.md). Live client behavior remains untested. |
| [#842](https://github.com/droidsam1/overreach/issues/842) | The [issue form](../.github/ISSUE_TEMPLATE/device-check.yml) parses as YAML. Five status fields align with the sample. The synthetic report includes Pass, Fail and Unsure. |
| [#843](https://github.com/droidsam1/overreach/issues/843) | [ADR-0072](adr/0072-recommendation-outcomes.md) proposes optional records, lifecycle rules and replay denominators. Recording stays unchanged pending the owner decision. |

## Partial progress on this branch

| Issue | Evidence and remaining work |
| --- | --- |
| [#11](https://github.com/droidsam1/overreach/issues/11) | File confirmation and conflict guards changed. Run the new Kit tests and the disposable-install checklist. Verify an external copy before deletion. Retest signing, renewal and restore on the actual device. |
| [#763](https://github.com/droidsam1/overreach/issues/763) | Eleven fake-client and reporting tests passed. The optional judge checks answer quotations and rubric output. The [real benchmark table](coaching-evals-results.md) awaits spending approval in #794. |
| [#837](https://github.com/droidsam1/overreach/issues/837) | Seven XCTest methods cover seeded flows including Plan findings, running intensity and Garmin setup. The exception list is empty. Run both devices and inspect violations. |
| [#838](https://github.com/droidsam1/overreach/issues/838) | The manual workflow defines four device and suite combinations. YAML and the failure manifest passed offline checks. Dispatch, artifacts and a run link remain pending. |
| [#839](https://github.com/droidsam1/overreach/issues/839) | Added a [capture review procedure](design/ui-consistency-audit.md#repeatable-capture-review-for-839). No captures were available for review, linked findings or issue updates. |
| [#840](https://github.com/droidsam1/overreach/issues/840) | Added a SwiftData restore, repeat restore and re-export test using the frozen v1 fixture. Its checksum passed. Run LegacyBackupRestoreTests on macOS and link the result. |
| [#841](https://github.com/droidsam1/overreach/issues/841) | Seven checklist tests passed. [Prepared sections](design/device-checklist.md) for #11 and #21 and the #90 link still need to be posted by a maintainer. |

## Prior implementation found on main

| Issue | Evidence and remaining work |
| --- | --- |
| [#380](https://github.com/droidsam1/overreach/issues/380) | Muscle balance alerts shipped in [PR #388](https://github.com/droidsam1/overreach/pull/388). Reconcile the tracker with the existing replay evidence. |
| [#500](https://github.com/droidsam1/overreach/issues/500) | Environmental run guidance shipped in [PR #699](https://github.com/droidsam1/overreach/pull/699). Signed-device provider checks, field coverage and release review remain. |
| [#506](https://github.com/droidsam1/overreach/issues/506) | The planner, Today and Plan integrations and fatigue placement are recorded as delivered in the priority list. Confirm remaining tracking tasks. |
| [#540](https://github.com/droidsam1/overreach/issues/540) | [PR #678](https://github.com/droidsam1/overreach/pull/678) registered document types, routed incoming URLs and documented the Files check. Run the cold and warm system handoff on iOS. |
| [#556](https://github.com/droidsam1/overreach/issues/556) | [PR #594](https://github.com/droidsam1/overreach/pull/594) added substitutions. ExerciseSubstitutionTests covers model behavior. Check the picker, resume, languages and VoiceOver on device. |
| [#557](https://github.com/droidsam1/overreach/issues/557) | [PR #595](https://github.com/droidsam1/overreach/pull/595) changed equipment handling. EquipmentLoadTests covers model behavior. Verify non-comparable loads, Undo and accessibility in the app. |
| [#587](https://github.com/droidsam1/overreach/issues/587) | Repeat easy-run effort comparison shipped in [PR #627](https://github.com/droidsam1/overreach/pull/627). Confirm acceptance with the owner. |
| [#672](https://github.com/droidsam1/overreach/issues/672) | [PR #714](https://github.com/droidsam1/overreach/pull/714) adjusted Garmin layout. Review the compact Accessibility XXXL captures and confirm on device. |
| [#761](https://github.com/droidsam1/overreach/issues/761) | [PR #847](https://github.com/droidsam1/overreach/pull/847) supplied the runner and deterministic evaluation. [PR #848](https://github.com/droidsam1/overreach/pull/848) expanded fixtures. Reconcile the open task with the CLI and current checks. |

## Device, evidence or release work

| Issue | Evidence and remaining work |
| --- | --- |
| [#21](https://github.com/droidsam1/overreach/issues/21) | Compare timings, taps, hesitation, accessibility and errors on iPhone. The generated list samples the first set only. |
| [#22](https://github.com/droidsam1/overreach/issues/22) | Requires release authority, signing, a verified build and distribution of the beta guide. |
| [#90](https://github.com/droidsam1/overreach/issues/90) | Design reference for #21. Record before and after observations before changing navigation. |
| [#247](https://github.com/droidsam1/overreach/issues/247) | Needs comparative captures, a screen review and owner approval of Train and Plan layouts. |
| [#349](https://github.com/droidsam1/overreach/issues/349) | A single-history replay cannot establish population thresholds. More suitable histories and hard sessions are needed. |
| [#384](https://github.com/droidsam1/overreach/issues/384) | The Plan finding has a simulator audit path. Large-text use and real VoiceOver navigation remain unverified. |
| [#501](https://github.com/droidsam1/overreach/issues/501) | Requires a HealthKit-capable signed device, Garmin-backed records and an Apple Health fallback comparison. |
| [#520](https://github.com/droidsam1/overreach/issues/520) | Compare manual and opt-in workouts under similar conditions. Record aggregate outcomes and one-handed Undo observations. |
| [#537](https://github.com/droidsam1/overreach/issues/537) | The running intensity screen has an audit path. Verify actual reading order and interaction across evidence states. |
| [#592](https://github.com/droidsam1/overreach/issues/592) | Requires consented histories with body mass for fuelling-threshold validation. |
| [#625](https://github.com/droidsam1/overreach/issues/625) | Evaluate intervention only once enough measured merge sessions are available. |
| [#660](https://github.com/droidsam1/overreach/issues/660) | The prior source review found no approved population and reuse basis. Wait for eligible source data. |

## Tracking issues

| Issue | Evidence and remaining work |
| --- | --- |
| [#472](https://github.com/droidsam1/overreach/issues/472) | Track coaching delivery across the runner, scoring and workflow comparison. |
| [#576](https://github.com/droidsam1/overreach/issues/576) | The evidence follow-ups retain real-history and validation dependencies. |
| [#656](https://github.com/droidsam1/overreach/issues/656) | Progress and benchmarks remain subject to source review, including #660. |
| [#724](https://github.com/droidsam1/overreach/issues/724) | The owner has deferred the start of the diagnostics journal. No data collection was enabled. |
| [#765](https://github.com/droidsam1/overreach/issues/765) | Metrics and hook code are present locally. Attribution and evidence for published outcomes remain open. |
| [#766](https://github.com/droidsam1/overreach/issues/766) | Review evaluation still requires seeded controls, approval and scoring. |
| [#767](https://github.com/droidsam1/overreach/issues/767) | Evaluation automation and routing require approvals and comparative results. |
| [#768](https://github.com/droidsam1/overreach/issues/768) | In-app coaching waits for benchmark evidence and an architecture decision. |
| [#805](https://github.com/droidsam1/overreach/issues/805) | The Swift size budget passed. The presentation splits remain sequenced behind the active readiness work. |
| [#836](https://github.com/droidsam1/overreach/issues/836) | Manual dispatch is available in the branch. Decide cadence, the recording default and where to track external validation. |

## Claimed by other pull requests

| Issue | Evidence and remaining work |
| --- | --- |
| [#779](https://github.com/droidsam1/overreach/issues/779) | [PR #832](https://github.com/droidsam1/overreach/pull/832) has the review cases claim. Await delivery of the controls. |
| [#808](https://github.com/droidsam1/overreach/issues/808) | [PR #822](https://github.com/droidsam1/overreach/pull/822) has the Today extraction claim. Avoid overlapping edits to the same files. |

## Waiting on dependencies or decisions

| Issue | Evidence and remaining work |
| --- | --- |
| [#725](https://github.com/droidsam1/overreach/issues/725), [#726](https://github.com/droidsam1/overreach/issues/726), [#727](https://github.com/droidsam1/overreach/issues/727), [#728](https://github.com/droidsam1/overreach/issues/728), [#729](https://github.com/droidsam1/overreach/issues/729), [#730](https://github.com/droidsam1/overreach/issues/730), [#731](https://github.com/droidsam1/overreach/issues/731), [#732](https://github.com/droidsam1/overreach/issues/732), [#733](https://github.com/droidsam1/overreach/issues/733), [#734](https://github.com/droidsam1/overreach/issues/734), [#735](https://github.com/droidsam1/overreach/issues/735), [#736](https://github.com/droidsam1/overreach/issues/736), [#737](https://github.com/droidsam1/overreach/issues/737), [#738](https://github.com/droidsam1/overreach/issues/738) | After #724 approval, deliver the journal, export and individual feature integrations in order, then validate the signed IPA. Each child requires a separate PR. |
| [#770](https://github.com/droidsam1/overreach/issues/770) | The owner must choose how to attribute agent sessions to pull requests. |
| [#771](https://github.com/droidsam1/overreach/issues/771), [#772](https://github.com/droidsam1/overreach/issues/772) | Join usage only after #769 and #770. Publish measured values only after validating that join. |
| [#780](https://github.com/droidsam1/overreach/issues/780), [#781](https://github.com/droidsam1/overreach/issues/781) | Approve the seeded cases from #779 before scoring them. Avoid publishing synthetic reviewer rankings. |
| [#782](https://github.com/droidsam1/overreach/issues/782) | The owner must choose the CI model and spending policy. |
| [#783](https://github.com/droidsam1/overreach/issues/783), [#784](https://github.com/droidsam1/overreach/issues/784) | Enable deterministic gates after #782. Weekly artifacts also need the judged results from #763. |
| [#785](https://github.com/droidsam1/overreach/issues/785) | The comparison settings and budget require approval. |
| [#786](https://github.com/droidsam1/overreach/issues/786), [#787](https://github.com/droidsam1/overreach/issues/787), [#788](https://github.com/droidsam1/overreach/issues/788) | Compare measured coaching, review and delivery scores first. Obtain approval of the model table before changing routing. |
| [#789](https://github.com/droidsam1/overreach/issues/789), [#790](https://github.com/droidsam1/overreach/issues/790), [#791](https://github.com/droidsam1/overreach/issues/791), [#792](https://github.com/droidsam1/overreach/issues/792), [#793](https://github.com/droidsam1/overreach/issues/793) | The priority list defers in-app coaching until #763 results. Decide the interface before shared operations, provider tools, Assistant integration and replay. |
| [#794](https://github.com/droidsam1/overreach/issues/794) | The owner must authorize the models, request limit, spending cap and stopping procedure. |
| [#809](https://github.com/droidsam1/overreach/issues/809), [#810](https://github.com/droidsam1/overreach/issues/810), [#811](https://github.com/droidsam1/overreach/issues/811), [#812](https://github.com/droidsam1/overreach/issues/812), [#813](https://github.com/droidsam1/overreach/issues/813), [#814](https://github.com/droidsam1/overreach/issues/814), [#815](https://github.com/droidsam1/overreach/issues/815), [#816](https://github.com/droidsam1/overreach/issues/816), [#817](https://github.com/droidsam1/overreach/issues/817), [#818](https://github.com/droidsam1/overreach/issues/818) | Follow the ordered extraction chain after #808. It covers Today choices and decisions, workouts, Plan and Today view sections. |
| [#844](https://github.com/droidsam1/overreach/issues/844) | Wait for the #836 recording decision and approval of the proposed data contract before changing saved workouts. |
| [#845](https://github.com/droidsam1/overreach/issues/845) | GitHub lists #844 as a blocker. Build and verify aggregate replay once the producer and record schema are available. |
| [#850](https://github.com/droidsam1/overreach/issues/850) | The comparison needs #763 scores, a pinned local model and the real coaching CLI. No paired runs were made. |

## Verification on Windows

- The seven focused Python suites passed 45 tests across the checklist, judge, metrics and hooks.
  The separate benchmark definition check passed. The full benchmark suite needs the Swift
  `overreach-coach` executable. No paid calls, credentials or personal data were used.
- Repository rules, staged checks, file budgets, localization (2,483 strings), whitespace,
  shell syntax and workflow and form parsing passed. The full local check passed 37 agent-tool
  tests and changed-line checks, then exited 1 because Docker was unavailable for Core.
- GitHub CLI, Swift, SwiftLint, Xcode, the simulator and a signed iPhone were unavailable.
  The new Swift tests have no runtime result. The backup test uses an in-memory SwiftData store.
  It cannot establish survival after deleting and reinstalling the app.
- On macOS, run `swift test --package-path Packages/OverreachKit --filter LegacyBackupRestoreTests`
  and the full package checks. Run the manual device matrix on the reviewed commit. Record the run
  URL, artifacts, incomplete screens and exceptions before treating any screen as verified.
