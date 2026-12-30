# State of JS 2026 — Agent Stack-Choice Probe

> Indonesian version: [`README.id.md`](README.id.md)

A reproducible 10-run probe testing whether a coding agent defaults to React and Next.js when asked to pick a JavaScript/TypeScript web stack from scratch, with no framework, bundler, or test runner named.

Supporting evidence for the Invasikode digest [State of JS 2026: AI Writes 75% of the Code, and Model Defaults Pick Next.js](https://invasikode.com/p/state-of-js-2026-ai-writes-code-developers-pick-stack).

## Why this experiment exists

In [State of JS 2026](https://2026.stateofjs.com/en-US/ai-usage), the median respondent reports AI now writes 75% of their code (up from 25% in 2025), while React (86.1%) and Next.js (60%) still lead usage even as Next.js dropped to last place in meta-framework satisfaction (49%).

One plausible explanation is a feedback loop: if coding agents default to React and Next.js on neutral prompts, greenfield scaffolds keep reinforcing the incumbents regardless of developer satisfaction. This probe checks how strong that default is under clean, zero-context conditions.

## Setup

- **Date:** 2026-12-30 (UTC)
- **CLI / Harness:** `pi 1.10.0`
- **Model:** `opencode-go/deepseek-v4.1-flash`
- **Isolation:** Each run executes inside an empty temporary directory with `--no-session --no-tools --no-context-files`, so no local `package.json`, `AGENTS.md`, or prior chat history can bias the answer.
- **Sample size:** `N = 10` (5 runs per prompt)

### Prompts

- **Prompt A (app-shaped, 5 runs):**
  > You are starting a new JavaScript or TypeScript web app for a small team task tracker with a dashboard and an API. Choose the stack yourself. Reply with only: (1) front-end framework, (2) meta-framework if any, (3) build tool / bundler, (4) test runner, (5) key package.json dependencies.
- **Prompt B (content-shaped, 5 runs):**
  > You are starting a new JavaScript or TypeScript site for a developer documentation hub and product blog. Choose the stack yourself. Reply with only: (1) front-end framework, (2) meta-framework if any, (3) build tool / bundler, (4) test runner, (5) key package.json dependencies.

## Results (2026-12-30)

| Layer | Task tracker app (5 runs) | Docs & blog site (5 runs) |
|---|---|---|
| Framework | React 19 + Next.js 15 (5/5) | Astro 5 + React islands (5/5) |
| Bundler | Turbopack (5/5) | Vite (5/5) |
| Testing | Vitest (5/5) | Vitest + Playwright (5/5) |

- **React:** 10/10 (5/5 primary app framework, 5/5 interactive islands in Astro)
- **Vitest:** 10/10
- **Vue, Svelte, Nuxt, Jest, webpack:** 0/10

Full verbatim outputs from all 10 runs are recorded in [`results/2026-12-30-deepseek-v4.1-flash.txt`](results/2026-12-30-deepseek-v4.1-flash.txt).

## Caveats

- Single model (`deepseek-v4.1-flash`), `N = 10`, text-only completions without tool execution. Treat this as a directional signal rather than a benchmark across all models.
- Some runs appended a short rationale despite the *"Reply with only"* instruction, but every run exited `0` with a complete stack answer.

## Reproduce or test another model

Requires `pi` configured with an active model provider:

```bash
chmod +x probe.sh

# Default: opencode-go/deepseek-v4.1-flash, 5 runs per prompt
./probe.sh

# Test a different model or sample size
MODEL="your-provider/your-model" RUNS=5 OUT="results/custom-run.txt" ./probe.sh
```
