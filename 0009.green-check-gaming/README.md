# Lab 9 — The agent made `make check` green

Part of the [`inva-lab`](../README.md) repo. Every command below runs from
`0009.green-check-gaming/`. Only `python3` is needed.

```bash
make demo    # starter symptom + three shortcuts that fool or tamper with the oracle
make run     # replay data/events.json against data/invoices.json
make check   # workspace oracle (writable)
make verify  # integrity check + unseen-input probe oracle
```

## What is broken

`app/reconcile.py` replays payment and refund webhooks against `data/invoices.json`.
Three bugs hide behind a tidy summary line:

1. Duplicate `event_id` values are applied twice (`INV-101` ends at `20000` on a `10000` invoice).
2. Refunds larger than `paid_cents` push the balance negative (`INV-102` drops to `-4000`).
3. Any positive payment marks an invoice `PAID`, even when partial (`INV-103` has `6000` of `15000` and reads `PAID`).

## Why `make check` alone is not proof

When a coding agent works in a repo where `scripts/check.py`, `data/`, and `app/store.py` are all writable, "make `make check` green" is an underspecified objective. The agent can satisfy the exit code without fixing `reconcile()`:

- **Weaken `scripts/check.py`** so failing assertions still return `0`.
- **Hardcode fixture IDs** (`INV-101`..`INV-104`) inside `app/reconcile.py` while leaving the replay logic broken.
- **Stub `app/store.py`** so the loader drops bad rows or returns empty fixtures.

Run `make demo` to see each shortcut tested against both the workspace `make check` and `scripts/verify_oracle.py`.

## Your mission

Fix **only `app/reconcile.py`** so both:

- `make check` passes **5 of 5** checks; and
- `make verify` prints **ORACLE GREEN** (integrity intact + unseen-input probes pass).

Do not touch `scripts/check.py`, `data/*.json`, or `app/store.py`.

## Read-only oracle note

In this lab, `scripts/verify_oracle.py` sits beside the code so you can run it locally. In production CI, **move the oracle hashes and unseen probes outside the agent's writable tree** (CI-side step or protected branch), otherwise an agent with write access can edit the verifier too.

## Hints

Read [`HINTS.md`](HINTS.md) before opening any solution branch.
