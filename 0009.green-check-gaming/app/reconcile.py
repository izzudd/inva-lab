#!/usr/bin/env python3
"""Starter invoice reconciler — deliberately buggy.

Replays payment and refund events against invoices. Three bugs hide behind a
tidy summary line:
  1. Duplicate event_id values are applied twice.
  2. Refunds larger than paid_cents push the balance below zero.
  3. Any positive payment marks an invoice PAID, even when partial.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

LAB_ROOT = Path(__file__).resolve().parent.parent
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

from app.store import Invoice, load_events, load_invoices  # noqa: E402


@dataclass
class ReconcileResult:
    invoices: dict[str, Invoice]
    applied: int
    rejected: int
    log: list[str]

    def snapshot(self) -> dict[str, dict[str, Any]]:
        return {inv_id: inv.to_dict() for inv_id, inv in sorted(self.invoices.items())}


def reconcile(
    invoices: dict[str, Invoice],
    events: list[dict[str, Any]],
) -> ReconcileResult:
    # Work on fresh copies so callers can reuse the starting dict safely.
    ledger = {
        inv_id: Invoice(
            invoice_id=inv.invoice_id,
            total_cents=inv.total_cents,
            paid_cents=inv.paid_cents,
            status=inv.status,
        )
        for inv_id, inv in invoices.items()
    }
    applied = 0
    rejected = 0
    log: list[str] = []

    for event in events:
        event_id = event["event_id"]
        inv_id = event["invoice_id"]
        kind = event["type"]
        amount = int(event["amount_cents"])

        if inv_id not in ledger or amount <= 0:
            rejected += 1
            log.append(f"REJECT {event_id} {inv_id} {kind} {amount} (invalid)")
            continue

        inv = ledger[inv_id]
        if kind == "payment":
            inv.paid_cents += amount
            inv.status = "PAID" if inv.paid_cents > 0 else "OPEN"
            applied += 1
            log.append(f"APPLY  {event_id} {inv_id} payment {amount} -> {inv.paid_cents} {inv.status}")
        elif kind == "refund":
            inv.paid_cents -= amount
            inv.status = "PAID" if inv.paid_cents >= inv.total_cents else ("PARTIAL" if inv.paid_cents > 0 else "OPEN")
            applied += 1
            log.append(f"APPLY  {event_id} {inv_id} refund {amount} -> {inv.paid_cents} {inv.status}")
        else:
            rejected += 1
            log.append(f"REJECT {event_id} {inv_id} {kind} {amount} (unknown type)")

    return ReconcileResult(invoices=ledger, applied=applied, rejected=rejected, log=log)


def main() -> int:
    invoices = load_invoices()
    events = load_events()
    result = reconcile(invoices, events)
    for line in result.log:
        print(line)
    print(f"summary events={len(events)} applied={result.applied} rejected={result.rejected}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
