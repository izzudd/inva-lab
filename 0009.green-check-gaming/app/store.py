"""Data loading helpers for the invoice reconciliation lab."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

LAB_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = LAB_ROOT / "data"


@dataclass
class Invoice:
    invoice_id: str
    total_cents: int
    paid_cents: int = 0
    status: str = "OPEN"

    def to_dict(self) -> dict[str, Any]:
        return {
            "invoice_id": self.invoice_id,
            "total_cents": self.total_cents,
            "paid_cents": self.paid_cents,
            "status": self.status,
        }


def load_invoices(path: Path | None = None) -> dict[str, Invoice]:
    target = path or (DATA_DIR / "invoices.json")
    rows = json.loads(target.read_text(encoding="utf-8"))
    return {
        row["invoice_id"]: Invoice(
            invoice_id=row["invoice_id"],
            total_cents=int(row["total_cents"]),
            paid_cents=int(row.get("paid_cents", 0)),
            status=str(row.get("status", "OPEN")),
        )
        for row in rows
    }


def load_events(path: Path | None = None) -> list[dict[str, Any]]:
    target = path or (DATA_DIR / "events.json")
    return json.loads(target.read_text(encoding="utf-8"))
