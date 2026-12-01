# yt-gate

Gate standar untuk semua video tiga channel (CourtsideCultureTV, TITIK BUTA,
How Companies Die). Satu-satunya sumber angka adalah `standards.yaml` di
folder ini — SKILL.md lain hanya merujuk id aturan (mis. SRC-001), tidak
menulis ulang ambangnya.

## Prinsip

- **Fail-closed:** check tak dikenal, tool crash, atau schema rusak = BLOCK.
  Video tidak lolos diam-diam.
- Gate hanya menilai hal biner deterministik. Penilaian subjektif (hook
  bagus atau tidak) tetap checklist manusia, bukan gate numerik.
- Prioritas: `standards.yaml` > profil channel > skill generik > saran.
  Profil channel boleh mengubah parameter, tidak boleh menurunkan BLOCK.
- Exit code: 0 lolos, 1 ada BLOCK, 2 WARN tanpa override, 3 error
  input/schema/tool. Override hanya untuk WARN dan wajib beralasan.

## Cara pakai

```bash
# Preflight sebelum upload
python3 gate.py check --video video.json --stage preflight --write

# Vonis 48 jam Shorts mode tes
python3 gate.py check --video video.json --stage evaluate --write
```

`video.json` mengikuti `video.schema.json`. `--write` menulis hasil ke
field `gates` dan `verdict` di file yang sama.

## Dua mode Shorts

- **tes** — mengukur minat topik/debat. Payoff boleh terbuka, tetapi payoff
  yang terpotong adalah BLOCK (SHT-001). Dievaluasi 48 jam: lolos bila
  stayed ≥ ambang, APV ≥ ambang, dan komentar memenuhi syarat di
  `standards.yaml`. Views di bawah `min_views` = inconclusive, bukan gagal.
- **cliffhanger** — mendorong ke video panjang. Payoff sengaja dipindah ke
  long; wajib `long_video_id` dan `link_ke_long` (SHT-002). Dievaluasi
  168 jam dari performa long-nya.

## Aturan (id di standards.yaml)

- SRC-001 claims_resolved (block): tidak ada klaim `unverified`.
- PKG-001 title_lint (warn): judul tidak kosong dan ≤100 karakter.
- PKG-002 thumbnail_present (block, long): thumbnail wajib ada.
- SHT-001 payoff_not_cut (block, tes): `script.payoff_cut` harus false.
- SHT-002 payoff_cut_with_link (block, cliffhanger): link ke long wajib.
- PUB-001 studio_matches_json (block): hash draft Studio = hash video.json.
- PUB-002 chapters_valid (block, long): mulai 00:00, ≥3 chapter, tiap ≥10 dtk.
- PUB-003 flags_explicit (block): made_for_kids dan synthetic_disclosure
  eksplisit (null = BLOCK).
- PUB-004 slot_free (block): tidak ada bentrok slot jadwal.

Ambang evaluasi dan daftar aturan hanya diubah di `standards.yaml`.
