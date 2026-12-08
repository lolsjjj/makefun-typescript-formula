# One-Shot TypeScript Prompt Formula

A single reusable prompt that turns a short brief into a strict, fully tested TypeScript build.

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/lolsjjj/makefun-typescript-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/lolsjjj/makefun-typescript-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

## The entry

> You are a senior TypeScript engineer. Build [APP] with [STACK]: strict mode on, no `any`, no type assertions, no `@ts-ignore`, exhaustive types at every API boundary; handle every error path explicitly — typed errors or a Result type, no silent catches, no TODOs left behind; write tests for the happy path, every error branch, and the edge cases in [CASES]; then run `npm run typecheck && npm test && npm run lint && npm run build` — all four must pass with zero warnings. Verify before you call it shipped: re-read your own diff, run the app end-to-end as a user, and report exactly what you ran, what passed, and the one riskiest assumption left. If any gate fails, fix it and re-run everything; never ship on a partial pass.

The entry text is 728 characters (not counting the trailing newline), inside the bounty limit of 1–1000 characters. It is a single line with no links and no wallet address. Fill in `[APP]`, `[STACK]`, and `[CASES]` to aim it at any project.

## How it works

`main.py` is a small standard-library-only publisher. It fingerprints `entry.txt` with SHA-256, checks the text against the bounty limits (1–1000 characters, non-blank, one line), copies the file to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the copy back and verifies both its digest and its text before reporting success. If any check fails, it exits non-zero without publishing anything.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## License

MIT
