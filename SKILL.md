---
name: kuis-anak
description: Bikin video kuis matematika anak SD vertikal 9:16 (Shorts/Reels/TikTok, ±20-25 dtk) dengan Remotion dan narasi ElevenLabs — satu soal, dua pilihan A/B, gaya kartun warna-warni (latar kuning garis, ungu malam, pink polkadot), ikon ubin, huruf tebal bergaris yang muncul per huruf tepat saat kata diucapkan, subtitle karaoke, hitung mundur "tiga dua satu", ajakan "pilih A tekan Like / pilih B tekan Subscribe", penutup "Mana pilihanmu?" tanpa membuka jawaban, musik + SFX yang berubah per adegan (prinsip retensi Mario Joos). Dari hulu ke hilir: soal, naskah narasi ElevenLabs, sinkron suara (whisper), render, loudness. Pakai skill ini setiap kali user minta "video kuis", "kuis matematika", "soal hitungan untuk anak", "kuis cepat A atau B", "konten edukasi anak SD", "buat 5 video kuis", "naskah narasi kuis", atau menyebut soal seperti "144 dibagi 12" untuk dijadikan video, walau tidak menyebut Remotion. Bukan untuk video 16:9 atau reels yang bukan kuis.
---

# Kuis anak SD 9:16 dengan narasi

Template jadi ada di `template/` (contoh: 7 x 8, pilihan 56/54, suara Zephlyn 21,2 dtk + ekor 1,6 dtk, 7 adegan). Per video cukup tiga hal: `src/soal.ts` (soal), `public/voice.mp3` (suara), dan `src/words.json` (transkrip). **Semua waktu mengikuti suara.** Tiap adegan dimulai tepat sebelum kalimatnya, dan judul, angka, kartu, hitung mundur serta subtitle muncul saat katanya diucapkan.

## Keputusan user (jangan diubah tanpa ditanya)
- **Pakai narasi ElevenLabs.** Versi tanpa voice over ditolak user karena "terlalu garing". Naskahnya 1 baris per adegan, polanya di `references/narasi.md`.
- **Jawaban tidak diungkap,** baik di layar maupun di suara. Karena itu soal harus benar: `soal.ts` melempar error kalau tidak tepat satu pilihan yang benar.
- **CTA seperti contoh:** "Kalau pilihanmu A, tekan Like!" dan "Kalau pilihanmu B, tekan Subscribe!".
- **Tanpa watermark/nama channel.** Satu soal per video, 1080x1920, 30 fps.
- **Jangan meniru video contoh 1:1** (nama "zonangka", soal 144:12 yang sama). Konsep dan gaya boleh, aset dan soal harus milik sendiri.

## Alur adegan (kenapa urutannya begini)
Prinsip Mario Joos: tiap blok 2-4 dtk adalah momen yang berbeda, tiap adegan membangun adegan berikutnya, dan akhirnya puncak.

| # | Adegan | Latar | Isi (muncul saat kata diucapkan) | Fungsi |
|---|---|---|---|---|
| 1 | hook | kuning garis | ubin kalkulator jatuh, "JAGO" lalu "BERHITUNG?" | tantangan ke harga diri anak |
| 2 | soal | ungu malam | "HASIL DARI", angka pertama menghitung naik, "x 8 ?" + ledakan cincin saat angka kedua disebut | soal dibangun bertahap |
| 3 | pilihan | pink polkadot | kartu dikocok, kartu A mendarat saat "56", kartu B saat "54" | momen "dibagikan kartu" |
| 4 | pikir | ungu malam | "JANGAN BURU-BURU!", stopwatch 3-2-1 ikut suara; musik turun, pad + detak jam | ketegangan, anak sempat berpikir |
| 5 | likeA | kuning | tombol Like YouTube asli (mode gelap), kartu mini A; kursor mengetuk saat "tekan", jempol terisi saat "Like" diucapkan | pemungutan suara A |
| 6 | subB | ungu | tombol Subscribe putih YouTube asli, diketuk saat "tekan" lalu berubah jadi "Subscribed" abu-abu dengan lonceng berdering | pemungutan suara B |
| 7 | akhir | pink | "MANA PILIHANMU?", kartu A/B melompat saat disebut; setelah kata terakhir: konfeti, terompet, "yey" | puncak (peak-end), lalu video berulang |

## Langkah
1. **Soal.** Kalau user hanya memberi topik atau kelas, pilih soal sendiri (lihat `references/soal.md`). Acak posisi jawaban benar antar video.
2. **Naskah narasi:** isi pola di `references/narasi.md` dengan angka ditulis huruf. Simpan `~/Downloads/narasi-kuis-<soal>.md` (versi polos + versi v3 bertag + tabel adegan + setelan) dan `.txt` polos. User membuat suaranya sendiri di ElevenLabs (atau TTS lain) lalu memberi file mp3-nya. Kalau ada akses browser ke akun ElevenLabs user, boleh dibuatkan, tapi minta izin dulu.
3. **Proyek:** `cp -R ~/.claude/skills/kuis-anak/template ~/Desktop/kuis-<slug>-remotion`, lalu `npm i` (atau `cp -c -R <proyek remotion lain>/node_modules .`). Salin suara ke `public/voice.mp3`. Template **tidak berisi gambar guru**. Kalau `public/guru/*.png` belum ada, buat dulu dengan prompt di `references/guru.md`, karena tanpa gambar itu render gagal.
4. **Transkrip per kata:** `ffmpeg -i public/voice.mp3 -ar 16000 -ac 1 scripts/a.wav`, lalu `whisper-cli -m <model> -f scripts/a.wav -l id -ml 1 -sow -oj -of scripts/words -np`, lalu `python3 -I scripts/words.py scripts/words.json src/words.json`. Untuk `<model>`, pakai whisper.cpp (`brew install whisper-cpp`) dengan model `ggml-large-v3-turbo-q5_0.bin` dari huggingface.co/ggerganov/whisper.cpp; cari dulu apakah model itu sudah ada di komputer user. Cetak ringkas `kata@detik` untuk dicek. `words.py` otomatis menggabung angka yang ditulis whisper sebagai kata ("lima puluh enam" → "56", "tiga, dua, satu" tetap 3 angka terpisah). Ejaan lain yang salah (mis. "like." → "Like!") diperbaiki di `FIX`.
5. **Isi `QUIZ` di `src/soal.ts`:** `hook` (2 baris, maksimal 11 huruf; sebaiknya kata yang diucapkan narator supaya muncul tepat waktu), `a`, `op` (`'+' '-' 'x' ':'`), `b`, `options` [A, B]. `soal.ts` mencari kata jangkar secara berurutan (berapakah, hasil, angka, operasi, apakah, A, B, jangan, buru-buru, 3/2/1, kalau, tekan, like, kalau, subscribe, pilihanmu, A, B). Kalau satu kata tidak ketemu, error-nya menyebut kata mana; biasanya naskah menyimpang dari pola atau whisper salah eja.
6. **Typecheck:** `npx tsc --noEmit --jsx react-jsx --esModuleInterop --resolveJsonModule --target es2023 --lib es2023,dom --module esnext --moduleResolution bundler --strict --skipLibCheck src/index.ts`. Pengecekan soal dan jangkar berjalan saat still/render.
7. **Cek still** satu per adegan, di dekat akhir tiap adegan (awal adegan = kata pertama kalimatnya − 0,12 dtk): `npx remotion still src/index.ts Quiz check/x_N.png --frame=N --scale=0.3 --log=error --timeout=120000`. Gabungkan dengan `ffmpeg -i a.png -i b.png ... -filter_complex hstack=inputs=8` (input ditulis satu per satu) dan lihat. Periksa: judul tidak patah baris, angka 3-4 digit muat di kartu, subtitle sesuai ucapan.
8. **Render** di latar belakang: `npx remotion render src/index.ts Quiz out/raw.mp4 --crf=18 --log=error --timeout=120000 --concurrency=4` (±1-2 menit).
9. **Audio & cek** (kalau skill `ffmpeg-skill` terpasang; kalau tidak, cukup `ffmpeg -i out/raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k <out>`): `python3 ~/.claude/skills/ffmpeg-skill/scripts/loudness.py out/raw.mp4 -o "$HOME/Desktop/Kuis <soal> - Shorts.mp4" --overwrite`, lalu `check.py <out> --platform shorts --json`, dan `look.py <out> --tiles 4x2 -o check/sheet.png` lalu lihat.
10. **Judul + deskripsi** (`.md` di samping video): misalnya `Kuis matematika cepat: 7 dikali 8, berapa hasilnya? 🧮`, deskripsi 1 kalimat + 5-8 hashtag (#kuismatematika #matematikaSD #belajarhitung #shorts #kuisanak). Jangan tulis jawabannya.

Beberapa soal sekaligus: tulis semua naskah dulu, lalu ulangi langkah 3-9 per soal. Render berikutnya baru mulai setelah render sebelumnya selesai (bundle diambil saat render mulai).

## Mengubah tampilan
- Warna hanya lewat token `C` di `src/data.ts` (TSX tanpa hex). Font: Lilita One untuk judul dan angka, Fredoka 700 untuk subtitle.
- `CUE.<adegan>.<kata>` = detik kata jangkar di dalam adegan. Pakai ini untuk waktu animasi, jangan angka tetap, supaya tetap sinkron dengan suara lain.
- `Word` = judul tebal yang muncul per huruf. `Sub` = subtitle dari kata yang diucapkan di adegan itu; angka dan CTA otomatis jadi pil kuning (`HL` di soal.ts), tanpa koma/titik di ujungnya.
- Komponen siap pakai: `Tile`, `Card`, `Burst`, `Twinkle`, `Ring`, `Pow`, `Tap`, `Confetti`, ikon SVG `Calculator`, `OpGlyph`, `Stopwatch`; tombol YouTube `YtLike` / `YtSub` (ikon Material, font Roboto, warna token `yt*`, ukuran `K`). Simbol operasi digambar sebagai SVG, bukan karakter font. Teks TSX tanpa emoji.
- Menambah adegan: tambahkan ke `SCENES` dan jangkarnya (soal.ts), komponennya ke `VIEW`, dan SFX-nya ke `SFX`. Momen baru harus berbeda dari adegan tetangga.

## Karakter guru (pemandu)
Guru berseragam PNS berdiri di kiri bawah di setiap adegan, dengan ekspresi berbeda per adegan. Subtitle ada di kolom kanan. Untuk mengganti ekspresi atau karakter, memotong lembar gambar, atau meminta prompt gambar, baca `references/guru.md`.

## Suara
- **Narasi** volume penuh.
- **Musik:** `beat.mp3` diturunkan ke separuh di bawah suara dan turun lagi saat hitung mundur, digantikan `pad.mp3` + `tick.wav` + `suspense.wav`. Volume penuh lagi setelah kata terakhir.
- **SFX** pelan dan jatuh di kata jangkar: pop di judul, whoosh di pergantian adegan, `digits` di angka, `coin` di Like, `notif` di Subscribe. Yang keras (`riser` → `horn` → `yeyy`) baru berbunyi setelah narasi selesai, supaya tidak menutupi suara.
- SFX dan musik sudah ada di `template/public/sfx/`. Kalau ada yang diganti, nama filenya harus tetap sama.

## Unggah (beri tahu user)
Penonton anak SD: di YouTube video **wajib** ditandai "Dibuat untuk anak-anak" (COPPA). Akibatnya komentar dan lonceng notifikasi mati dan iklan terbatas. Kalau mengunggah lewat tool otomatis, `made_for_kids` harus ditanyakan ke user, jangan diasumsikan.

## Akhiri laporan dengan
- path video dan `.md` judul,
- soal, pilihan, dan posisi jawaban benar (hanya untuk user),
- angka dari check.py,
- catatan "belum ditonton utuh / mix belum didengar".
