# Kuis Anak: skill Claude Code untuk video kuis matematika anak SD

Skill [Claude Code](https://claude.com/claude-code) untuk membuat video kuis matematika vertikal 9:16 (YouTube Shorts / Reels / TikTok, ±20-25 detik) dengan [Remotion](https://www.remotion.dev).

Setiap video berisi satu soal dengan dua pilihan, A atau B. Gayanya kartun warna-warni dengan guru sebagai pemandu. Teks dan subtitle muncul tepat saat narator mengucapkannya. Ada hitung mundur 3-2-1, lalu ajakan "pilih A tekan Like, pilih B tekan Subscribe" dengan tombol YouTube. Jawaban sengaja tidak dibuka, supaya penonton menjawab lewat Like atau Subscribe.

## Contoh hasil
| Soal | Ajakan Like | Penutup |
|:---:|:---:|:---:|
| <img src="docs/1-soal.jpg" width="250" alt="Adegan soal: HASIL DARI 7 x 8 ? dengan guru berpikir"> | <img src="docs/2-like.jpg" width="250" alt="Adegan ajakan: tombol Like YouTube diketuk, guru dua jempol"> | <img src="docs/3-akhir.jpg" width="250" alt="Adegan penutup: MANA PILIHANMU? kartu A 56 dan B 54, guru berkedip"> |

*Contoh kuis 7 x 8. Gambar guru di screenshot ini dibuat dengan prompt di `references/guru.md`; buat versimu sendiri.*

## Pasang
```bash
git clone https://github.com/Gebang-Studio/Kuis-Anak ~/.claude/skills/kuis-anak
```
Butuh: Node.js 18+, ffmpeg, Python 3 (dengan Pillow dan numpy untuk memotong gambar), dan [whisper.cpp](https://github.com/ggerganov/whisper.cpp) (`brew install whisper-cpp`) dengan model `ggml-large-v3-turbo-q5_0.bin`.

## Yang harus kamu buat sendiri
Repo ini **tidak berisi gambar guru dan suara narasi**.
1. **Gambar guru (7 ekspresi).** Pakai prompt di [`references/guru.md`](references/guru.md) di generator gambar apa saja (ChatGPT, Gemini, Midjourney, dsb). Potong lembarnya dengan `template/scripts/cut_guru.py`. Daftar nama file ada di [`template/public/guru/README.md`](template/public/guru/README.md).
2. **Suara narasi.** Buat di ElevenLabs atau TTS lain dari naskah yang dibuatkan skill ini. Polanya ada di [`references/narasi.md`](references/narasi.md).

SFX dan musik latar sudah termasuk di `template/public/sfx/`.

## Pakai
Di Claude Code, minta misalnya: *"buat video kuis 6 x 9 untuk kelas 3"*. Claude akan:
1. membuat naskah narasi;
2. menunggu file suaramu;
3. mentranskrip suara per kata;
4. menyinkronkan semua adegan ke suara;
5. merender video;
6. menyamakan volume ke -14 LUFS;
7. menuliskan judul dan deskripsi.

Detail alurnya ada di [`SKILL.md`](SKILL.md).

## Catatan unggah
Video untuk anak wajib ditandai **"Dibuat untuk anak-anak"** di YouTube (COPPA).
