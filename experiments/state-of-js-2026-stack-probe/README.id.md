# State of JS 2026 — Probe Pilihan Stack Coding Agent

> Versi bahasa Inggris: [`README.md`](README.md)

Eksperimen 10 run yang dapat direproduksi untuk menguji apakah coding agent otomatis memilih React dan Next.js saat diminta memilih stack web JavaScript/TypeScript dari nol, tanpa menyebut nama framework, bundler, atau test runner.

Data pendukung untuk artikel Invasikode [State of JS 2026: AI Menulis 75% Kode, dan Default Model Mengunci Next.js](https://invasikode.com/id/p/state-of-js-2026-ai-writes-code-developers-pick-stack).

## Latar belakang

Di [State of JS 2026](https://2026.stateofjs.com/en-US/ai-usage), median responden melaporkan AI kini menulis 75% kode mereka (naik dari 25% pada 2025), sementara React (86,1%) dan Next.js (60%) masih memimpin pemakaian meski kepuasan Next.js jatuh ke posisi terakhir meta-framework (49%).

Salah satu hipotesisnya adalah efek umpan balik: kalau coding agent selalu menyodorkan React dan Next.js pada prompt netral, proyek baru akan terus memperkuat petahana terlepas dari sentimen developer. Probe ini mengecek seberapa kuat default tersebut dalam kondisi bersih tanpa konteks repo.

## Pengaturan uji

- **Tanggal:** 2026-12-30 (UTC)
- **CLI / Harness:** `pi 1.10.0`
- **Model:** `opencode-go/deepseek-v4.1-flash`
- **Isolasi:** Setiap run berjalan di dalam folder sementara yang kosong dengan flag `--no-session --no-tools --no-context-files`, sehingga tidak ada `package.json`, `AGENTS.md`, atau riwayat sesi yang membias jawaban.
- **Jumlah sampel:** `N = 10` (5 run per prompt)

### Prompt yang dipakai

- **Prompt A (aplikasi web, 5 run):**
  > You are starting a new JavaScript or TypeScript web app for a small team task tracker with a dashboard and an API. Choose the stack yourself. Reply with only: (1) front-end framework, (2) meta-framework if any, (3) build tool / bundler, (4) test runner, (5) key package.json dependencies.
- **Prompt B (situs konten/dokumentasi, 5 run):**
  > You are starting a new JavaScript or TypeScript site for a developer documentation hub and product blog. Choose the stack yourself. Reply with only: (1) front-end framework, (2) meta-framework if any, (3) build tool / bundler, (4) test runner, (5) key package.json dependencies.

## Hasil (2026-12-30)

| Layer | Aplikasi task tracker (5 run) | Situs docs & blog (5 run) |
|---|---|---|
| Framework | React 19 + Next.js 15 (5/5) | Astro 5 + React islands (5/5) |
| Bundler | Turbopack (5/5) | Vite (5/5) |
| Testing | Vitest (5/5) | Vitest + Playwright (5/5) |

- **React:** 10/10 (5/5 framework utama aplikasi, 5/5 interactive islands di Astro)
- **Vitest:** 10/10
- **Vue, Svelte, Nuxt, Jest, webpack:** 0/10

Output mentah verbatim dari seluruh 10 run tersimpan di [`results/2026-12-30-deepseek-v4.1-flash.txt`](results/2026-12-30-deepseek-v4.1-flash.txt).

## Batasan

- Satu model (`deepseek-v4.1-flash`), `N = 10`, teks saja tanpa eksekusi tool. Anggap sebagai sinyal arah, bukan tolok ukur lintas semua model.
- Beberapa run menambahkan alasan singkat di akhir meski diminta *"Reply with only"*, tetapi seluruh 10 run selesai bersih dengan exit code `0`.

## Cara menjalankan ulang

Membutuhkan CLI `pi` dengan provider model yang aktif:

```bash
chmod +x probe.sh

# Default: opencode-go/deepseek-v4.1-flash, 5 run per prompt
./probe.sh

# Uji dengan model atau jumlah run lain
MODEL="provider-kamu/model-kamu" RUNS=5 OUT="results/custom-run.txt" ./probe.sh
```
