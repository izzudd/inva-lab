# inva-lab

Lab praktik untuk [invasikode.com](https://invasikode.com) — belajar dengan cara mentok dulu,
bukan dengan cara membaca *happy path*.

Tiap lab adalah repo kecil yang **jalan**, sengaja dibuat lambat atau salah dengan cara yang
realistis, dan punya garis akhir yang bisa diperiksa mesin. Tugasmu bukan membaca, tapi bikin
`make check` hijau.

## Daftar lab

Direktori diberi prefix angka supaya urutannya kelihatan langsung di repo: kerjakan dari yang
paling awal, karena tiap lab menganggap kamu sudah melewati lab sebelumnya.

| Lab | Topik | Bentuk masalahnya |
|---|---|---|
| [`0004.mutation-and-scope/`](0004.mutation-and-scope/) | Nilai default fungsi, mutasi vs penugasan, scope | kasir kafe: tiap nota isinya pesanan yang sama, total Rp0 |
| [`0005.error-messages/`](0005.error-messages/) | Pesan error yang bisa dibaca, nomor baris, kode keluar | importer CSV: 0 dari 4 baris jelek dilaporkan |
| [`0001.n-plus-one/`](0001.n-plus-one/) | N+1 query, index yang hilang | endpoint feed: 41 query, 1,1 detik |
| [`0002.idempotency/`](0002.idempotency/) | Idempotensi, unique key, lost update | webhook: 1 event dikirim 4× jadi 4 baris ledger |
| [`0003.reconciliation/`](0003.reconciliation/) | Satu fakta dari dua jalur, job yang boleh diulang | webhook + job rekonsiliasi: 6 pembayaran jadi 12 baris ledger |
| [`0007.echo-loop/`](0007.echo-loop/) | Sinkronisasi dua arah, echo loop webhook, siapa pemilik sebuah field | sync produk: 40 write per produk, dan produk yang sudah hilang dari supplier masih dijual |
| [`0008.stale-writes/`](0008.stale-writes/) | Update tidak berurutan, waktu kejadian vs waktu tiba, lost update | layanan stok: mug terbaca 4 padahal di rak ada 6, dan topi terjual saat stok nol |
| [`0009.green-check-gaming/`](0009.green-check-gaming/) | Kepemilikan oracle, cek read-only, probe input baru | reconciler invoice: `make check` exit hijau padahal semua bug masih hidup |

## Eksperimen

Probe mandiri dan log mentah yang dapat direproduksi untuk mendukung artikel digest dan teardown Invasikode disimpan di [`experiments/`](experiments/):

| Eksperimen | Topik | Ringkasan |
|---|---|---|
| [`experiments/state-of-js-2026-stack-probe/`](experiments/state-of-js-2026-stack-probe/) | Default pilihan stack coding agent (State of JS 2026) | 10 prompt bersih ke `DeepSeek V4.1 Flash` (`pi 1.10.0`): Next.js 5/5 untuk aplikasi, Astro 5/5 untuk docs, Vitest 10/10, Vue/Svelte/Jest 0/10 |

Lab `0004`, `0005`, `0007` dan `0008` adalah **titik masuk level pemula**: cukup `python3` yang sudah ada di
mesinmu — tanpa Docker, tanpa database, tanpa `pip install`. Tiga lab sisanya level produksi
(FastAPI + Postgres + Docker).

## Cara pakai

```bash
git clone https://github.com/izzudd/inva-lab.git
cd inva-lab/0001.n-plus-one     # atau direktori lab mana pun
make up      # nyalain database + API, seed data
make bench   # lihat angkanya dulu sebelum mengubah apa pun
make check   # target yang harus kamu capai
```

Lab `0004`, `0005`, `0007` dan `0008` nggak butuh langkah di atas — cukup:

```bash
cd inva-lab/0004.mutation-and-scope
make demo    # lihat gejalanya dulu
make check   # target yang harus kamu capai
```

Tiga lab sisanya butuh Docker. Nggak perlu install Python, Node, atau Postgres di mesinmu —
semuanya jalan di dalam container. Port yang dipakai: `58000`/`55432` (lab `0001.n-plus-one`),
`58100`/`55433` (lab `0002.idempotency`), `58102`/`58103`/`55434` (lab `0003.reconciliation`).
Lab `0004` dan `0005` nggak memakai port sama sekali.

Urutan yang disarankan: `0004.mutation-and-scope`, lalu `0005.error-messages`, lalu
`0007.echo-loop`, lalu `0008.stale-writes` (keempatnya cuma butuh `python3`), baru `0001.n-plus-one`,
`0002.idempotency`, dan `0003.reconciliation` — lab
terakhir menganggap kamu sudah menyelesaikan lab idempotensi, karena kode awalnya memang hasil
dari lab itu.

Nama direktori boleh berubah; nama project Docker-nya dikunci di tiap `docker-compose.yml`
(`name:`), jadi container dan volume-mu nggak ikut berubah kalau foldernya di-rename.

## Jawabannya di mana

Semua jawaban ada di branch **`solusi`**, dipisah per direktori lab. Jangan dibuka sebelum
kamu mentok — kalau kamu cuma membacanya, kamu dapat ilmunya sama seperti membaca tutorial
biasa, dan itu justru yang pengin kita hindari.

```bash
git diff main solusi -- 0001.n-plus-one/
```

Tiap lab juga punya `HINTS.md` dengan tiga tingkat petunjuk. Pakai itu dulu.

## Aturan mainnya

- **Angka di README tiap lab adalah hasil pengukuran, bukan perkiraan.** Kalau kamu mengubah
  sesuatu di dalam lab dan angkanya jadi beda, itu karena mesinmu beda — laporkan lewat issue.
- **Jangan ubah dataset jadi lebih kecil** supaya targetnya gampang. Dataset itu titik soalnya.
- Kalau kamu nyerah, tulis di mana kamu nyerah. Itu bagian dari latihannya.

## Lisensi

MIT — pakai, ubah, dan sebarkan sesukamu.
