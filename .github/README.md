# BOTW-Android-ID

Terjemahan **bahasa Indonesia** untuk [BOTWRecompAndroid](https://github.com/mamcjr/BOTWRecompAndroid), port Android tidak resmi dari *The Legend of Zelda: Breath of the Wild*.

Repo ini adalah fork. Semua kerja keras port-nya milik pembuat aslinya (mamcjr dan kontributor proyek asli). Yang ditambahkan di sini hanya terjemahan dan alur build.

> **Status: beta.** Terjemahan sudah mencakup menu aplikasi dan teks sistem Android, tapi masih perlu uji lebih luas di perangkat. Laporkan teks yang terpotong atau salah lewat Issues.

## Yang diterjemahkan

- Menu aplikasi (layar awal, pengaturan, kontrol, dan lain-lain): 850 teks
- Teks sistem Android (shortcut, error driver, notifikasi, uji mikrofon): 68 string
- Dialog di dalam game **tidak** diterjemahkan. Teks game mengikuti bahasa game yang dipilih, karena game aslinya tidak punya bahasa Indonesia.

## Cara memakai

1. Unduh APK dari halaman [Releases](https://github.com/jvrs-0/BOTW-Android-ID/releases) (atau dari tab Actions, bagian Artifacts, kalau belum ada rilis).
2. Pasang APK di HP (ARM64, Android 11 ke atas, mendukung Vulkan).
3. Siapkan folder game milikmu sendiri yang berisi `exefs` dan `romfs`. **File game tidak disertakan di sini.**
4. Atur bahasa HP ke **Indonesia**, atau pilih bahasa per-aplikasi di Pengaturan HP (Android 13 ke atas).
5. Mulai ulang aplikasi. Menu akan tampil dalam bahasa Indonesia.

### Soal pilihan "Bahasa" di Pengaturan

Pilihan **Bahasa** di Pengaturan aplikasi hanya mengatur teks di dalam game (dialog Zelda). Game aslinya tidak punya bahasa Indonesia, jadi **Otomatis** akan tampil sebagai "Otomatis (Inggris)". Ini normal. Menu aplikasi tetap berbahasa Indonesia karena mengikuti bahasa HP, bukan pilihan ini. Biarkan tetap **Otomatis**, atau pilih bahasa lain kalau mau dialog game dalam bahasa itu.

## Build sendiri

Build otomatis lewat GitHub Actions:

1. Buka tab **Actions**, pilih **Build APK**, ketuk **Run workflow**.
2. Tunggu sampai selesai, lalu unduh **BOTW-Android-ID-debug** di bagian Artifacts.

Alur build lengkap ada di `.github/workflows/build.yml`.

## Ikut menerjemahkan

- Aturan singkat: jangan ubah kode format seperti `%s` dan `%d`, hindari kata ganti orang, dan istilah teknis seperti shader, driver, mod, dan overlay dibiarkan bahasa Inggris.
- Cek kelengkapan terjemahan dengan `python3 tools/cek_terjemahan_id.py` dari root repo.
- Kirim perbaikan lewat Pull Request atau Issue.

## Kredit dan lisensi

- Port asli: [mamcjr/BOTWRecompAndroid](https://github.com/mamcjr/BOTWRecompAndroid)
- Proyek ini mengikuti lisensi repo asli. Lihat berkas lisensi di repo ini.
- Ini proyek penggemar, tidak berafiliasi dengan Nintendo. Kamu harus memiliki salinan game yang sah dan mengekstraknya sendiri.

## README asli

README bahasa Inggris dari proyek asli ada di [README.md](/README.md).
