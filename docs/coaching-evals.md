# Coaching benchmark runner

The runner sends synthetic athlete summaries, plans and exercise catalogs to Claude through the
coaching CLI tools. It scores the returned v2 plan against fixture assertions and CLI diagnostics.
Answer checks remain unchecked by default. Opt into a separate answer judge with `--judge on`;
the judge sees only the answer text, scenario facts and answer-check lists. Invalid JSON or any
quote that is not an exact answer substring marks the corresponding check `judge_error`.

```sh
python3 -m pip install anthropic
swift build --package-path Packages/OverreachCore --product overreach-coach
coach="$(swift build --package-path Packages/OverreachCore --show-bin-path)/overreach-coach"
```

Set `ANTHROPIC_API_KEY` in your environment, then run one synthetic smoke scenario.

```sh
python3 scripts/eval_coaching.py --coach "$coach" --scenario two-day-lifter --runs 1 --out eval-results/smoke.jsonl
python3 scripts/eval_coaching.py --report eval-results/smoke.jsonl
```

Judged runs are opt-in and use `claude-sonnet-5-5` at temperature 0 by default. The judge is given
an explicit response schema and ordered check and rubric items. Blank positive-evidence quotes and
malformed responses produce `judge_error`; reports show the count. Set an approved
judge model explicitly with `--judge-model`. JSONL records contain answer text, judge model and
judge input/output token counts. Reports include judged pass rates and mean rubric rating.
The publication report remains pending owner authorization in #794; no paid result is included.

The default model is `claude-haiku-5-5`. Omit `--scenario` and `--runs` to use every checked
scenario and the run count from the manifest. Set `--skill off` to use the baseline prompt.
The runner creates a timestamped JSONL file in the git-ignored `eval-results/` directory by default.
It creates a new file each time. Use a fresh path for repeated runs with `--out`.
Payment estimates remain empty until model prices are configured.
