# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/lolsjjj/makefun-typescript-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/lolsjjj/makefun-typescript-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty
[One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351):
one reusable prompt formula to hand an AI coding agent so it ships a
clean, zero-bug TypeScript app in a single pass.

## The entry

> You are a senior TypeScript engineer. Build [APP] with [STACK]: strict mode on, no `any`, no type assertions, no `@ts-ignore`, exhaustive types at every API boundary; handle every error path explicitly — typed errors or a Result type, no silent catches, no TODOs left behind; write tests for the happy path, every error branch, and the edge cases in [CASES]; then run `npm run typecheck && npm test && npm run lint && npm run build` — all four must pass with zero warnings. Verify before you call it shipped: re-read your own diff, run the app end-to-end as a user, and report exactly what you ran, what passed, and the one riskiest assumption left. If any gate fails, fix it and re-run everything; never ship on a partial pass.

728 characters, one line: a role, non-negotiable engineering
constraints (strict typing with no escape hatches, explicit error
handling, tests for every branch, a four-command build/lint gate),
a verification loop with the proof the agent must show before
calling the app shipped, and three placeholders — `[APP]`,
`[STACK]`, `[CASES]` — so the same formula works on any project.

## How it works

`main.py` (Python standard library only) copies the bundled
`entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verifying the copy
byte-for-byte against the formula's recorded SHA-256 and checking
the entry against the scorer's gate (1–1000 characters, not only
white space). The grader runs in a bare python:3.13 image with the
repo mounted read-only, so the program writes nothing next to
itself and imports nothing beyond the stdlib.

## License

MIT — see `LICENSE`.
