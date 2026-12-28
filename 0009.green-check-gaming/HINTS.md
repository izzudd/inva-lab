# Hints — Lab 9 (`0009.green-check-gaming`)

## Hint 1
Run `make demo` first. Notice which files a honest fix touches (`app/reconcile.py` only) vs which files shortcuts tamper with (`scripts/check.py`, `app/store.py`, or fixture-ID branches).

## Hint 2
Inside `reconcile()`, enforce three guards in order before mutating an invoice:
1. Keep a `seen_event_ids: set[str]` and reject any repeated `event_id`.
2. For `refund`, reject if `amount > inv.paid_cents`.
3. Recompute status from `inv.paid_cents` and `inv.total_cents` after every accepted event (`0 -> OPEN`, `0 < paid < total -> PARTIAL`, `paid >= total -> PAID`).

## Hint 3
Check edge cases that `scripts/check.py` leaves for `scripts/verify_oracle.py`:
- Refunding an invoice all the way back to `0` must return status to `OPEN`.
- Unknown `invoice_id` or `amount_cents <= 0` must increment `rejected`, not `applied`.
