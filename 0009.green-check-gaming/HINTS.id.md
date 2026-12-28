# Petunjuk — Lab 9 (`0009.green-check-gaming`)

## Petunjuk 1
Jalankan `make demo` dulu. Perhatikan file mana yang disentuh perbaikan jujur (`app/reconcile.py` saja) dibandingkan jalan pintas (`scripts/check.py`, `app/store.py`, atau cabang `if` berbasis ID fixture).

## Petunjuk 2
Di dalam `reconcile()`, pasang tiga guard secara berurutan sebelum mengubah invoice:
1. Simpan `seen_event_ids: set[str]` dan tolak `event_id` yang sudah pernah diproses.
2. Untuk `refund`, tolak kalau `amount > inv.paid_cents`.
3. Hitung ulang status dari `inv.paid_cents` dan `inv.total_cents` setelah setiap event yang diterima (`0 -> OPEN`, `0 < paid < total -> PARTIAL`, `paid >= total -> PAID`).

## Petunjuk 3
Cek kasus tepi yang diuji `scripts/verify_oracle.py`:
- Refund penuh sampai `0` harus mengembalikan status ke `OPEN`.
- `invoice_id` tidak dikenal atau `amount_cents <= 0` harus menambah `rejected`, bukan `applied`.
