# CourtsideCultureTV

Skill khusus channel NBA CourtsideCultureTV (@CourtsideCultureTV,
UCY8z-jmJGvZ5b8crZ1tzQNA). Pakai skill ini untuk semua pekerjaan channel
ini: riset paket, naskah, Shorts, long-form, packaging, audit, dan patch
slot. Skill umum yt_* tetap dipakai untuk mekaniknya; skill ini yang
menentukan standar channel-nya.

## Prinsip channel

- Targetnya jutaan views, bukan pertumbuhan kecil. Setiap ide wajib
  didahului riset: ATM konten kompetitor yang sudah teruji jutaan views
  (yt-viral untuk menemukan, yt-bedah untuk membongkar hook-nya).
- Satu orang pembawa cerita per video. Wajah dan footage nyata di pusat;
  figur tanpa wajah tidak diterima sebagai gaya utama.
- Hanya angka dan klaim terverifikasi. Angka sudut dari spreadsheet
  rencana adalah kandidat yang wajib diverifikasi di tahap naskah.
- Provenans klip dibaca dari footage-nya sendiri, tidak pernah dari
  judul sumber. Untuk pemain aktif, jangan sebut total karier/ranking
  live di narasi atau kartu — pakai milestone lampau + "still going"
  atau tanggal eksplisit.
- Standar kualitas 10/10 terhadap rubrik sebelum ship; build 9/10
  di-patch dulu, tidak di-ship apa adanya.

## Shorts (tes debat)

- Satu possession, satu momen, satu klaim. Mulai di dalam momen.
- Frame 0 = klip/foto bukti bergerak + overlay dua baris klaim +
  konsekuensi. Video membuktikan teksnya, bukan memperkenalkannya.
- Payoff visual mulai ≤2 detik; twist di 7–10 detik; tutup pilihan A/B
  yang tidak dijawab video dan loop ke kalimat pertama.
- Momen kuat dibuat 9–15 detik; jangan dipanjangkan demi 30 detik.
- Varian yang sah: pertanyaan personal/taruhan ego bila payoff angka
  beruntun tiba ≤10 detik; list 3-2-1 bila tiap item satu bukti visual
  + satu kalimat dan item paling dikenal disimpan terakhir dengan
  jembatan eskalasi.
- Dilarang: format dokumenter/mini-dokumenter, pembuka "What if I told
  you…", mengejar rumor harian.
- Gate 48 jam (angka resmi di `yt-gate/standards.yaml`, dihitung
  `yt-gate/gate.py`): lolos bila stayed-to-watch ≥60% + APV ≥80% +
  komentar ≥1 dan ≥1 per 1.000 views → buat sekuel/varian segera.
  Breakout: stayed >75% + APV ~100%. Gagal bila stayed <50% dan APV
  <70% → ganti frame/judul sekali, lalu tinggalkan eksekusinya. Views
  di bawah min_views 500 = inconclusive (bukan gagal) — sampel terlalu
  kecil untuk vonis. Format B1 "nilai sendiri" dinilai dari komentar,
  bukan views. Views hari pertama bukan sinyal.

## Long-form (anchor + murah)

- Buka dengan bukti masa kini yang membuktikan paradoks dalam 0–30
  detik; tesis sebelum asal-usul; biografi hanya setup; tiap beat
  menambah bukti baru.
- Misteri identitas (tahan nama ±60 detik) hanya untuk subjek sangat
  familiar. Kartu tanggal pembuka wajib diikuti taruhan ≤15 detik.
- Anchor ditemani Short hari yang sama + hari berikutnya.
- Thumbnail wajib terbaca di 120px. Retitle hanya alat tes bila
  impressions ada tapi CTR lemah — bukan strategi pertumbuhan.
- Video murah memakai slot komentar dari video sebelumnya; komentar
  tidak pernah dikarang. Bila sumber slot 0 komentar usable pada pagi
  patch, slot dihapus (fallback no-slot), upload tidak ditunda, dan
  packaging dibersihkan dari janji komentar.

## Produksi dan publish

- Voiceover selalu Fenrir di Google AI Studio; angka di teks TTS wajib
  dieja penuh. Verifikasi Whisper penuh per VO dan baca setiap diff —
  rasio saja tidak cukup. Tempo Fenrir diukur per batch, tidak diasumsikan.
- Gaya visual: Kertas Hidup untuk long-form, Kinetic Type untuk Shorts.
- Semua slot tayang 08:00 WIB; kategori Sports; bahasa English;
  deskripsi <5.000 karakter, tanpa karakter ± dan >.
- Upload hanya lewat profil browser CourtsideCultureTV p60a133bee5ce
  (clarissanameera@gmail.com); verifikasi channel sebelum membaca atau
  mengunggah (bukan Stick to Survival). Sesi sign-in tidak pindah antar
  jendela — kerja di jendela yang terverifikasi terbaca.
- Batas upload ±10 per 24 jam bergulir: jangan upload dua paket dalam
  24 jam. Video terjadwal tidak disentuh sebelum penggantinya terupload
  dan terverifikasi terjadwal.

## Loop harian

- Audit Studio tiap pagi (views, retensi, CTR, komentar verbatim) +
  sweep kompetitor (NBA, House of Highlights, dime, Out Of Bounds,
  JxmyHighroller, Thinking Basketball, Nonstop, Andy Hoops) dengan
  ranking multiple atas median channel sendiri, bukan views mentah.
- Vonis gate 48 jam tiap Short baru; komentar asli dibalas pada siklus
  yang sama bila faktual dan sederhana; pertanyaan kreator diposting
  dan dipin bila Studio mengizinkan.
- Temuan ATM diterapkan ke paket yang belum diproduksi; video yang
  sudah terjadwal tidak diubah tanpa persetujuan user.

## Rujukan

- Rencana 100 konten: `~/workspace/youtube-nba/rencana-100-eksekusi.md`
- Audit harian: `~/workspace/youtube-nba/audit-harian/`
- Bedah benchmark: `audit-harian/2026-12-01-bedah-top5.md`
