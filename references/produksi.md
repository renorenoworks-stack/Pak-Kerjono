# Produksi gambar, komik dan video

## Pilih format sesuai alat

| Kebutuhan | Susunan | Keluaran |
| --- | --- | --- |
| Video sederhana dari gambar | Pakai satu PNG asli dan beberapa kartu teks, atau 3–4 panel bergantian yang sudah diperiksa. | MP4 vertikal bila alat tersedia, sampul, teks siap salin dan jadwal. |
| Video dengan gerakan | Muat PNG dan satu frame awal untuk setiap adegan. Pakai gerak kecil yang dapat diulang. | Storyboard, prompt dan klip bila dibuat. |
| Feed komik | Buat satu ilustrasi atau empat panel terurut. Pertahankan alur baca kiri ke kanan, lalu ke bawah. | Gambar 1080 × 1350, teks tiap balon dan caption. |
| Carousel Instagram | 5–6 slide 4:5. Tampilkan konflik dalam 6–9 kata di sampul. Beri hasil kecil di slide kedua dan satu ide per slide. | Gambar terpisah, urutan ekspor, teks alternatif dan CTA akhir. |
| Tips gambar TikTok | Susun 3–5 gambar vertikal. Tunjukkan satu masalah, contoh yang bisa diikuti, lalu langkah sederhana. | Foto berurutan atau komik MP4. |
| Story | Rasio 9:16. Satu pesan, 1–2 kalimat dan ruang satu stiker utama. | Sebutkan polling, pertanyaan atau slider. Untuk repost, tulis ID induk dan teks tambahan saja. |

## Komik 9 detik tanpa animasi rumit

1. Buat kanvas vertikal 1080 × 1920. Pertahankan perbandingan lebar dan tinggi PNG. Sisakan ruang untuk pertanyaan, ajakan, tombol kanan dan keterangan bawah. Periksa pratinjau di ponsel.
2. Pilih format awal **0–2 detik** untuk konflik, **2–6** untuk perkembangan, **6–8** untuk punchline dan **8–9** untuk reaksi yang bisa kembali ke gambar awal. Perlihatkan masalah sejak gambar pertama.
3. Jika memakai paket Studio lama, gunakan tiga kartu **0–3**, **3–6**, **6–9**. Pertahankan perbedaan antara jadwal kartu Studio dan ritme TikTok. Satu versi cukup untuk satu ekspor.
4. Tambahkan teks di editor seperti CapCut atau Canva supaya huruf bisa dikoreksi. Gunakan kontras kuat, kalimat pendek dan ukuran terbaca. Letakkan balon ucapan dekat sumber ucapan. Jangan tutupi mata, kumis atau map.
5. Uji dalam kondisi senyap. Tambahkan suara sendiri atau efek yang boleh dipakai jika dibutuhkan. Bila memakai musik, sediakan opsi pengganti dan catat hak per kanal. Jangan menanam audio khusus satu platform di master bersama.
6. Ekspor master bersih tanpa logo platform. Putar satu kali penuh dan dua kali berulang. Lihat apakah akhir memberi cukup waktu untuk tertawa tanpa menunda awal berikutnya.

## Prompt Grok dan Gemini Veo

- Terapkan [acuan karakter](karakter.md) dan lampirkan master PNG. Siapkan satu frame awal per adegan. Jika sumber berupa komik 4 panel, tentukan urutan dan pisahkan panel ketika model mencampur adegan. Jangan membuat tokoh tambahan dari gambar rangkap.
- Tulis prompt gerak dalam bahasa Inggris. Masukkan dialog Indonesia persis bila perlu. Nyatakan format, durasi akhir, identitas, satu gerak per bagian, kamera, arah pandang, posisi objek, waktu dan larangan eksplisit. Simpan teks layar di daftar terpisah untuk editor.
- Untuk Grok, patuhi batas proyek **maksimal 2.406 karakter termasuk spasi dan 370 kata** per prompt. Hitung gabungan instruksi, dialog dan larangan yang benar-benar ditempel. Gunakan [contoh](../templates/grok.txt) untuk mengukur panjang. Jika berlebih, ringkas detail latar terlebih dahulu.
- Untuk Veo, gunakan peta waktu yang sama dan periksa dukungan durasi alat saat produksi. Jika perlu, gabungkan beberapa klip dan potong di editor agar total 9 detik. Jangan menempatkan semua adegan sebagai empat gambar bergerak sekaligus.
- Kunci usia, garis rambut, wajah, warna kulit, mata, kumis, anatomi, baju, pulpen, tali, tas dan map. Izinkan kedipan dan gerak kecil. Hindari perubahan bentuk, pergantian pakaian, perpindahan properti, latar ramai, logo, watermark, teks acak dan gerak kamera mendadak.
- Kasus khusus **Recruitment 99%**. Buat bilah kemajuan dengan kedua ujung terlihat sepanjang klip. Sisakan margin. Tambahkan angka dan tulisan “HRD Not Found” di editor. Bila ujung terpotong, kecilkan bilah atau lebarkan ruang di panel. Periksa ulang di seluruh durasi.

## Serah terima dan QC

Beri ID baru berbentuk `PK-YYYYMMDD-R1` setelah mengecek benturan. Gunakan akhiran `F1` untuk Feed dan `S1` untuk Story. Tambahkan versi revisi pada nama berkas. Jangan mengganti ID arsip.

| Berkas | Periksa |
| --- | --- |
| `ID_v01.mp4` | 1080 × 1920, 9 detik untuk format utama, H.264 dan AAC bila ada audio, bisa diputar, tanpa watermark, adegan urut. |
| `ID_COVER.jpg` | Konflik terlihat walau ukuran kecil. Jangan mengungkap kejutan terakhir. |
| `ID_CAPTION.txt` | Salinan teks per kanal, keyword, CTA dan tag yang relevan. |
| `MANIFEST.json` atau log kerja | Versi, ID, pilar, waktu WIB, sumber master, hak audio, status QC, status unggah tiap kanal. |

Pisahkan status naskah, panel, render, siap ditinjau, siap unggah dan tayang. Beri bukti aktual untuk setiap perpindahan. Bila hanya diminta prompt, serahkan prompt lengkap tanpa mengklaim MP4 sudah jadi.
