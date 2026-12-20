# Catatan Proyek BOTW-Android-ID

Repo: https://github.com/jvrs-0/BOTW-Android-ID
Fork dari: https://github.com/mamcjr/BOTWRecompAndroid (aplikasi asli, menu awalnya Inggris/Portugis)
Tujuan: menerjemahkan aplikasi ke bahasa Indonesia.
Perangkat uji: Tecno Pova Neo 3 (Android).

## Status terakhir

- [x] Menu aplikasi (ImGui, C++): `runtime/ui/i18n_id.inc`, 850 teks
- [x] Pendaftaran bahasa "id": `runtime/ui/i18n.mm` (tabel `kId`) dan `runtime/settings.c` (`own[]`, plus "in" -> "id" untuk Android lama)
- [x] Teks sistem Android (shortcut, error driver, notifikasi, uji mikrofon): `android/botwrecompandroid/app/src/main/res/values-in/strings.xml`, 68 string
- [x] Daftar bahasa per-aplikasi Android 13+: `res/xml/locales_config.xml` (ditambah `id`)
- [x] Skrip cek terjemahan: `tools/cek_terjemahan_id.py`
- [ ] README berbahasa Indonesia (belum, belum diminta)
- [ ] Build APK dan uji di HP (belum dites di perangkat)

## Cara kerja bahasa menu

- Kunci tabel adalah teks Inggris persis seperti di kode. Kalau kunci tidak ketemu di tabel, teks tampil Inggris (tidak crash).
- Menu mengikuti bahasa HP kalau "Language" di app = Auto. Bahasa Indonesia tidak ada di daftar bahasa game (game tidak punya teks Indonesia), jadi tidak bisa dipilih manual di app. Cara pilih: atur bahasa HP ke Indonesia, atau (Android 13+) bahasa per-aplikasi di Pengaturan HP.
- Menu berubah setelah aplikasi dimulai ulang.
- Test tanpa ganti bahasa HP: variabel lingkungan `LARECOMP_HOST_LANG=id`.
- Folder resource Android memakai `values-in` (kode lama untuk Indonesia, jalan di semua versi Android).

## Aturan terjemahan (biar konsisten)

- Jangan mengubah: `%s`, `%d`, `%.0f`, `%%`, `\n`, `##%d_%d` (ID ImGui), dan spasi/`\n` di awal atau akhir kunci. Skrip cek memeriksa ini.
- Hindari kata ganti orang; kalau terpaksa pakai "Anda".
- Istilah yang dibiarkan Inggris: shader, driver, frame rate, frame time, overlay, co-op, room, host, mod, save, cheat, cutscene, controller, upscaler, bloom, depth of field, ambient occlusion, GPU/CPU/RAM, Vulkan, Turnip, FSR, LSFG, amiibo, nama menu game.
- Pilihan kata: On = Hidup, Off = Mati, Auto = Otomatis, Match display = Sesuai layar, Unlocked = Bebas, Screen = Layar, Mute = Bisukan, Reset = Setel ulang, Restore defaults = Kembalikan ke bawaan, Play = Main, Quit = Keluar, Remove/Delete = Hapus, Import/Export = Impor/Ekspor, Installed = Terpasang.
- Teks "100%" atau "1% ..." di dalam kalimat aman (bukan format), skrip sudah mengabaikannya.

## Kalau aplikasi asli (mamcjr) update

Sekali saja, tambahkan remote:

```
cd ~/BOTW-Android-ID
git remote add upstream https://github.com/mamcjr/BOTWRecompAndroid.git
```

Setiap ada update:

```
cd ~/BOTW-Android-ID
git fetch upstream
git merge upstream/main
python3 tools/cek_terjemahan_id.py
```

- Kalau ada konflik, biasanya di `runtime/ui/i18n.mm` dan `runtime/settings.c` (baris tabel bahasa dan `own[]`). Pertahankan baris `kId` / `TABLE("id", kId)` / `"id"` dan baris `in` -> `id`.
- Skrip akan mencetak jumlah teks baru dan menulis `string_baru.txt`. Kirim file itu ke Claude dengan prompt:

> Ini daftar teks baru BOTWRecompAndroid. Terjemahkan ke bahasa Indonesia mengikuti Catatan_Proyek_BOTW_Android_ID.md (aturan terjemahan), kembalikan dalam format entri `{"Inggris", "Indonesia"},` untuk runtime/ui/i18n_id.inc dan format `<string>` untuk values-in/strings.xml.

- Teks yang usang (sudah dihapus upstream) boleh dibiarkan, tidak merusak apa pun.
- Setelah update, jalankan skrip lagi sampai "Belum diterjemahkan: 0" dan "Format tidak cocok: 0".

## Prompt Termux untuk push (update berikutnya)

```
cd ~/BOTW-Android-ID
git status
git add -A
git commit -m "Update terjemahan Indonesia"
git push origin main
```

Login GitHub: username `jvrs-0`, password = Personal Access Token (scope `repo`).
Email git: `359377082+jvrs-0@users.noreply.github.com`

## Riwayat

- 2026-12-20: tabel menu Indonesia (850 teks) di-push, commit 667cbbc.
- 2026-12-20: values-in (68 string), locales_config, skrip cek, catatan ini.

## Hal yang belum diketahui / perlu dicek saat uji

- Tampilan teks Indonesia (lebih panjang dari Inggris) di tombol/baris sempit: cek apakah ada yang terpotong.
- Layar awal (launcher) memakai tabel yang sama lewat `tr()`; pastikan tampil Indonesia setelah mulai ulang.
- Teks dalam game (dialog Zelda) tetap bahasa game yang dipilih; tidak ada teks Indonesia di game aslinya.
