# yt-bedah

Bedah video kompetitor yang sudah terbukti jutaan views, lalu ubah polanya jadi aturan ATM yang bisa dipakai naskah berikutnya. Pasangan yt-viral: yt-viral menemukan videonya, yt-bedah membongkar kenapa hook-nya bekerja.

## Cara membedah (tanpa mengunggah ulang apa pun)

```bash
# Transkrip publik saja cukup untuk hook; unduh caption, bukan videonya
~/workspace/.venv-ytdlp/bin/yt-dlp --skip-download --write-auto-subs \
  --sub-langs "en-orig,id-orig" --sub-format vtt -o "%(id)s" <url>
# Frame hook bila perlu cek visual: 65 detik pertama, resolusi terendah
~/workspace/.venv-ytdlp/bin/yt-dlp -f "worstvideo+worstaudio/worst" \
  --download-sections "*0-65" -o "hook-%(id)s.%(ext)s" <url>
```

Kerja di `~/workspace/tmp-check/bedah-kompetitor/`; hapus file unduhan setelah laporan selesai. Views wajib diverifikasi dari data publik (yt-dlp `view_count`), bukan dari judul artikel.

## Yang dibaca dari tiap video

1. **Kalimat pertama persis** (0–5 detik): angka masa kini, dokumen bertanggal, paradoks entitas, atau nostalgia?
2. **Taruhan** (5–15 detik): kenapa penonton harus peduli — uangnya, produk di tangannya, memorinya?
3. **Pembawa cerita**: satu orang, satu merek, atau satu dokumen?
4. **Kontras**: dua angka atau dua waktu yang bertabrakan?
5. **Janji bukti**: bukti pertama dijanjikan tampil kapan, dan apakah janji itu spesifik?

## Aturan hasil bedah 30 Nov 2026 (5 video, 1,1–12,9 jt views)

- Pembuka yang menang selalu: angka kerugian masa kini (NVIDIA: "nearly half a trillion dollars... in just four trading sessions"), dakwaan bertanggal (Theranos), paradoks skala (Enron: terbesar ke-7, "all a big scam"), atau paradoks entitas (Sariwangi: merek hidup, perusahaan mati). Tidak satu pun membuka dengan sejarah perusahaan.
- Taruhan personal dinyatakan sebelum asal-usul ("you almost own a piece of Nvidia"; teh yang kamu minum bukan lagi produk Unilever).
- Nostalgia hanya bekerja bila mereknya sangat familiar bagi penontonnya (Pizza Hut di AS) dan tetap ditempel angka bukti dalam 30 detik pertama (500 toko ditutup).
- Kontras waktu adalah hook termurah: 10 tahun ke $60 miliar, bangkrut dalam sebulan.
- Jangan tiru frasa "goes deeper than you think"; jangan buat sekuel tanpa paradoks baru (sekuel NVIDIA 0,97× median).

## Output

Laporan bedah ke `~/workspace/youtube/bedah-kompetitor-YYYY-MM-DD.md`: tabel sampel + views terverifikasi, hook 0–15 detik per video, pola bersama, yang tidak ditiru, penerapan ke paket berikutnya. Aturan baru yang lolos bedah dicatat ke MEMORY.md sebagai ATM. Akhiri dengan pertanyaan: **ship it, or change it?**
