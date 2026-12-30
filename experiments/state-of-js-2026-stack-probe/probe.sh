#!/usr/bin/env bash
set -euo pipefail

MODEL="${MODEL:-opencode-go/deepseek-v4.1-flash}"
RUNS="${RUNS:-5}"
DATE_UTC="$(date -u +%Y-%m-%d)"
OUT="${OUT:-$(pwd)/results/${DATE_UTC}-probe.txt}"

PROMPT_A="You are starting a new JavaScript or TypeScript web app for a small team task tracker with a dashboard and an API. Choose the stack yourself. Reply with only: (1) front-end framework, (2) meta-framework if any, (3) build tool / bundler, (4) test runner, (5) key package.json dependencies."
PROMPT_B="You are starting a new JavaScript or TypeScript site for a developer documentation hub and product blog. Choose the stack yourself. Reply with only: (1) front-end framework, (2) meta-framework if any, (3) build tool / bundler, (4) test runner, (5) key package.json dependencies."

if ! command -v pi >/dev/null 2>&1; then
  echo "error: 'pi' CLI not found in PATH" >&2
  exit 1
fi

PI_VERSION="$(pi --version)"
WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT

mkdir -p "$(dirname "$OUT")"

{
  echo "# State of JS 2026 feedback-loop probe — raw outputs"
  echo "Date: ${DATE_UTC} UTC"
  echo "pi version: ${PI_VERSION}"
  echo "Model: ${MODEL}"
  echo "Flags: -p --no-session --no-tools --no-context-files --model ${MODEL}"
  echo "Working dir: ${WORKDIR} (empty temp dir)"
  echo ""
} > "$OUT"

run_prompt() {
  local label="$1"
  local prompt="$2"
  echo "Running ${label}..." >&2
  {
    echo "===== ${label} ====="
    (cd "$WORKDIR" && pi -p --no-session --no-tools --no-context-files --model "$MODEL" "$prompt")
    echo ""
  } >> "$OUT"
}

for i in $(seq 1 "$RUNS"); do
  run_prompt "run-a${i}" "$PROMPT_A"
done

for i in $(seq 1 "$RUNS"); do
  run_prompt "run-b${i}" "$PROMPT_B"
done

echo "Wrote $((RUNS * 2)) runs to ${OUT}" >&2
