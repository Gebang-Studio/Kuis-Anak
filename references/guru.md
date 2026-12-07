# Karakter guru (pemandu kuis): ekspresi + prompt gambar

Status: **sudah dipasang di template.** Komponen `Guru` ada di `Quiz.tsx`, dan gambarnya ada di `public/guru/`.
- Posisi guru di kiri bawah, ukuran 630 px, dengan garis putih seperti stiker. Badannya menempel ke tepi bawah layar.
- Subtitle ada di kolom kanan (x 560-950), supaya tidak tertutup guru dan tidak tertutup tombol Shorts.
- Tiap adegan punya satu ekspresi. Saat adegan mulai, guru melompat masuk. Saat kata kunci diucapkan, guru memantul sedikit (`hits` di `GURU`).

| Adegan | File `public/guru/` |
|---|---|
| hook | `menunjuk.png` (menunjuk penonton: "...jago **kamu**") |
| soal | `berpikir.png` |
| pilihan | `ke-atas.png` (dua tangan menunjuk ke kartu) |
| pikir | `tegang.png` |
| likeA | `jempol.png` |
| subB | `hati.png` |
| akhir | `kedip.png` |

**Mengganti karakter**:
1. Siapkan PNG transparan 800x800 dengan nama yang sama. Badan harus terpotong rata dan menempel di tepi bawah. Kepala dibuat kira-kira sama besar di semua gambar. Kalau ada yang lebih kecil, misalnya karena tangan terangkat, perbesar gambar itu.
2. Kalau sumbernya lembar berlatar putih, pakai `scripts/cut_guru.py` (butuh Pillow + numpy). Panel dinomori dari kiri ke kanan, lalu dari atas ke bawah.
   - Lembar dasar 3x3: `python3 -I scripts/cut_guru.py dasar.png public/guru 3 1:jempol,5:kedip,7:hati`
   - Lembar tambahan 2x2: `python3 -I scripts/cut_guru.py tambahan.png public/guru 2 1:berpikir,2:menunjuk,3:tegang,4:ke-atas`
3. Lihat hasilnya di atas latar ungu dan kuning. Pastikan tidak ada sisa panel tetangga di tepi gambar.

Gaya karakter: guru laki-laki Indonesia, 3D chibi kartun, berseragam PNS khaki dengan papan nama "GURU". Guru yang sama muncul di setiap video sebagai pemandu, jadi channel punya ciri khas. Ekspresinya berganti per adegan supaya tiap momen terasa berbeda (prinsip variasi Mario Joos).

## Ekspresi per adegan

| Adegan | Kalimat narator | Ekspresi | Asal gambar |
|---|---|---|---|
| hook | "Seberapa jago kamu berhitung?" | kepalan tangan, wajah serius dan bersemangat | lembar dasar #2 |
| soal | "Berapakah hasil dari 7 x 8?" | berpikir, tangan di dagu | lembar tambahan #1 |
| pilihan | "56? Atau 54?" | dua tangan menunjuk ke atas, ke arah kartu | tambahan #4 |
| pikir | "Jangan buru-buru… 3, 2, 1" | tegang, gigit jari sambil memegang stopwatch | tambahan #3 |
| likeA | "…tekan Like!" | dua jempol, tertawa | dasar #1 |
| subB | "…tekan Subscribe!" | tangan membentuk hati, mata hati | dasar #7 |
| akhir | "Jadi, mana pilihanmu?" | kedip + tanda damai, menyimpan rahasia jawaban | dasar #5 |

Ekspresi **yang tidak dipakai:**
- **menguap:** memberi kesan bosan dan membuat penonton pergi.
- **menangis:** tidak ada momen "salah" karena jawaban tidak diungkap.
- **kacamata hitam:** simpan untuk variasi hook, misalnya "SOAL GAMPANG!".
- **bersedekap:** terkesan galak. Pakai hanya sebagai cadangan untuk adegan pikir.

## Cara membuat
- Pakai generator gambar yang menerima gambar referensi (ChatGPT/GPT-image, Gemini, Midjourney `--cref`, dsb).
- **Urutannya:**
  1. Buat lembar dasar 3x3 dulu.
  2. Lampirkan lembar dasar itu sebagai referensi.
  3. Buat lembar tambahan 2x2.
- Kalau wajah berubah antar panel, buat satu gambar per ekspresi. Bagian CHARACTER, FRAMING, dan RULES tetap dipakai tanpa diubah; yang diganti hanya bagian PANELS dengan satu pose.
- **Cek hasilnya:**
  - Tulisan "GURU" terbaca benar dan tidak ada teks lain.
  - Jam tangan ada di pergelangan yang sama.
  - Jumlah jari normal.
  - Latarnya putih polos.
- Potong tiap panel menjadi PNG transparan dan simpan dengan nama seperti di tabel atas.

## Prompt 1: lembar dasar 3x3 (tanpa referensi)
```
Create a 3x3 sticker sheet of ONE consistent character showing 9 different expressions. The character must look identical in every panel: same face, same hairstyle, same uniform, same 3D style, same proportions and the same framing.

CHARACTER:
A young Indonesian male teacher in cute chibi 3D cartoon style, Pixar-like soft render. Big head, short body. Thick, glossy black hair, voluminous and swept up and back. Large warm brown eyes with white highlights. Thick dark eyebrows. Rosy pink cheeks and smooth light-tan skin. Khaki Indonesian civil-servant (PNS) short-sleeve uniform shirt with shoulder epaulettes, two chest pockets with buttoned flaps, a small black name tag reading "GURU" above the left pocket, a small gold emblem pin above the right pocket, and a white undershirt at the collar. Black wristwatch on his left wrist.

FRAMING: Waist-up, centered, facing the viewer. Pure white background (#FFFFFF), with generous white space between panels so each one can be cut out cleanly. Soft studio lighting, no cast shadows on the background.

PANELS (left to right, top to bottom):
1. HAPPY THUMBS UP: eyes closed in a big laugh, mouth wide open, both thumbs up.
2. DETERMINED: both fists raised at chest height, eyebrows angled down, mouth a firm small frown, "I'm ready!" energy.
3. CRYING: wiping a tear with a white tissue, eyebrows tilted up, teary eyes.
4. SURPRISED: both open palms raised beside his face, eyes wide, mouth a small "o".
5. WINK PEACE: winking one eye, confident smile, peace sign with the right hand near his face.
6. YAWNING: eyes closed, covering a wide yawn with one hand.
7. LOVE: heart-shaped red eyes, happy open smile, both hands forming a heart at chest height, small red hearts floating around him.
8. COOL: black sunglasses, relaxed smirk, shaka hand sign.
9. STERN: arms crossed, one eyebrow raised, slight frown.

RULES: No other text or letters anywhere except "GURU" on the name tag. No extra props beyond those described. No background scenery, no frames, no borders, no panel numbers.
```

## Prompt 2: lembar tambahan 2x2 (lampirkan lembar dasar sebagai referensi)
```
Use the attached image as the character reference. Create a 2x2 sticker sheet of the SAME character with 4 new expressions. Keep him identical to the reference: same face, same hairstyle, same uniform, same 3D style, same proportions and the same framing in every panel.

CHARACTER (must match the reference exactly):
A young Indonesian male teacher in cute chibi 3D cartoon style, Pixar-like soft render. Big head, short body. Thick, glossy black hair, voluminous and swept up and back. Large warm brown eyes with white highlights. Thick dark eyebrows. Rosy pink cheeks and smooth light-tan skin. Khaki Indonesian civil-servant (PNS) short-sleeve uniform shirt with shoulder epaulettes, two chest pockets with buttoned flaps, a small black name tag reading "GURU" above the left pocket, a small gold emblem pin above the right pocket, and a white undershirt at the collar. Black wristwatch on his left wrist.

FRAMING: Waist-up, centered, facing the viewer. Pure white background (#FFFFFF), with generous white space between panels so each one can be cut out cleanly. Soft studio lighting, no cast shadows on the background.

PANELS:
1. top-left, THINKING: right index finger and thumb resting on his chin, eyes looking up and to the side, one eyebrow raised, lips pressed in a small curious "hmm" pout. Calm and focused.
2. top-right, POINTING AT VIEWER: right arm stretched toward the camera with the index finger pointing straight at the viewer (slight foreshortening), big confident friendly grin, eyebrows raised, energetic "YOU!" feeling.
3. bottom-left, NERVOUS COUNTDOWN: holding a small round red stopwatch up near his face with one hand, biting the fingernail of the other hand, eyes wide and looking sideways at the stopwatch, eyebrows tilted up, a tiny sweat drop on his temple. Tense but cute, not scared.
4. bottom-right, POINTING UP: both arms raised high, both index fingers pointing straight up (at something above him), eyes wide with excitement, mouth in a small open "ooh!" shape, eyebrows raised.

RULES: No other text or letters anywhere except "GURU" on the name tag. No extra props beyond those described. No background scenery, no frames, no borders, no panel numbers. Same art style, color grading and level of detail as the reference sheet.
```

## Variasi
- **Guru perempuan:** ganti "male teacher" dengan "female teacher". Rambutnya diganti, misalnya "black hijab neatly wrapped" atau "shoulder-length black hair". Seragam dan papan nama tetap sama.
- **Seragam lain:** batik untuk hari Kamis/Jumat, atau kaos olahraga. Ganti hanya kalimat seragamnya.
