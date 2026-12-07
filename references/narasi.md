# Naskah narasi ElevenLabs (1 baris = 1 adegan)

`src/soal.ts` mencari kata-kata ini secara berurutan, jadi pertahankan kata yang **ditebalkan**. Contoh soal 7 x 8: "Seberapa jago kamu berhitung? / Berapakah hasil dari tujuh... dikali delapan? / Apakah lima puluh enam? Atau lima puluh empat? / Jangan buru-buru! Tiga... dua... satu... / Kalau pilihanmu A, tekan Like! / Kalau pilihanmu B, tekan Subscribe! / Jadi... mana pilihanmu? A? Atau B?"

1. hook: "Seberapa jago kamu berhitung?" (sebaiknya memuat kata pertama tiap baris hook)
2. soal: "**Berapakah hasil** dari <a>... **<dikali|dibagi|ditambah|dikurang>** <b>?"
3. pilihan: "**Apakah** <A>? Atau <B>?"
4. pikir: "**Jangan buru-buru**! **Tiga... dua... satu...**"
5. likeA: "**Kalau** pilihanmu **A**, **tekan Like**!"
6. subB: "**Kalau** pilihanmu **B**, **tekan Subscribe**!"
7. akhir: "Jadi... mana **pilihanmu**? **A**? Atau **B**?"

- **Angka:** tulis dengan huruf (56 = "lima puluh enam"). Whisper biasanya mengembalikannya sebagai "56". Kalau terpecah per kata, `scripts/words.py` menggabungkannya otomatis.
- **Jawaban** jangan pernah diucapkan.
- **Dua versi:** polos (Multilingual v2) dan Eleven v3 dengan tag [excited] [curious] [whispers] [playfully].
- **Suara:** ramah anak, Stability ±40-50%, Speed 1.0-1.1. Yang sudah dipakai user: "Zephlyn - Calm, Neutral and Measured" (s50, sim75, v4).
