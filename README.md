# yt-agent-skills

Repo skill agent untuk produksi YouTube: 14 skill yang dipakai agent untuk riset, naskah, packaging, produksi, dan publish. Setiap skill adalah folder berisi `SKILL.md` (playbook), `skill.yaml` (metadata), dan tool Python bila ada.

Sumber: 12 skill awal dari youtube-agent-skill (Jakeschincariol, MIT, v1.0.0), ditambah skill lokal hasil kerja produksi TITIK BUTA / How Companies Die / CourtsideCultureTV.

## Daftar skill

| Skill | Fungsi |
|---|---|
| yt-viral | Temukan video yang benar-benar bekerja di niche, ranking per kelipatan median channel |
| yt-bedah | Bedah video kompetitor jutaan views jadi aturan ATM (baru, 30 Nov 2026) |
| yt-plan | Rencana upload mingguan/bulanan sesuai kapasitas nyata |
| yt-script | Naskah video + 21 formula hook, skor hook |
| yt-package | Judul + thumbnail sebagai satu pasangan, lint sebelum publish |
| yt-retention | Analisis retensi, cari titik penonton pergi |
| yt-edit | Cek edit: dead air dan ritme potongan |
| yt-shorts | Temukan Shorts di dalam video panjang dari transkrip |
| yt_shorts_build_check | Cek build Shorts: overflow teks, wajah tertutup, payoff terpotong |
| yt-chapters | Chapter YouTube dari transkrip, tervalidasi aturan YouTube |
| yt-seo | Deskripsi, tag, dan metadata pencarian |
| yt-comment | Draf balasan komentar dengan suara kreator |
| yt-audit | Audit channel ujung ke ujung: packaging, konsistensi, 15 detik pertama |
| yt_publish | Upload, jadwalkan, verifikasi, dan ganti video di YouTube Studio |

## Cara pakai

Skill aktif tinggal di folder custom skills agent; repo ini adalah salinan publik berversi yang sudah dibersihkan dari ID profil browser dan metadata internal. Untuk memasang: salin folder skill ke folder custom skills agent, lalu agent memilihnya sendiri dari deskripsi di `skill.yaml`.

## Aturan repo

- Ubah skill aktif dulu, uji jalan, baru salin ke repo dan commit. Salinan publik tidak memuat ID profil browser, evidence handle internal, atau catatan perbaikan internal.
- Aturan baru hasil bedah/riset masuk ke SKILL.md skill terkait, bukan ke README.
- Tool Python diuji sebelum commit (`python3 <tool>.py --help` atau run contoh di SKILL.md).

## Lisensi

MIT. Lihat `LICENSE`. Dua belas skill awal berasal dari youtube-agent-skill (Jakeschincariol, MIT, v1.0.0); skill lokal tambahan diterbitkan dengan lisensi yang sama.
