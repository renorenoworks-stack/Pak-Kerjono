---
name: pak-kerjono
description: Gunakan untuk proyek Homeless Media Pak Kerjono, @pakkerjono dan serial Perjuangan Pak Kerjono. Susun ide, komik, gambar, prompt Grok atau Veo, video 9 detik, kalender, caption, Instagram Feed dan Story, TikTok, Reels, Shorts, mirroring, evaluasi dan produk Lynk.id dengan karakter konsisten. Telusuri juga keputusan lama, versi kalender dan status konten.
---

# Pak Kerjono · Homeless Media

Ceritakan perjuangan mencari kerja dari sudut pandang bapak Indonesia yang lugu, cemas, lucu dan gigih. Buat penonton merasa punya teman seperjuangan. Arahkan sindiran ke situasi yang janggal. Pertahankan martabat pelamar dan rekruter.

## Buka acuan visual lebih dahulu

1. Muat [PNG master dari repo](assets/pak-kerjono.png). Bila hanya membaca GitHub, ambil berkas asli dari [halaman gambar](https://github.com/renorenoworks-stack/Pak-Kerjono/blob/main/assets/pak-kerjono.png) atau melalui konektor GitHub. Gunakan berkas PNG sebagai masukan visual aktual. Tautan di dalam prompt saja tidak memuat gambar.
2. Cocokkan dengan [PAK KERJONO.png di Drive](https://drive.google.com/file/d/1LjJ8e7I1awaZHCAh48_tpsR1uYm9KGI7/view?usp=drivesdk) dalam [folder acuan Pak Kerjono](https://drive.google.com/drive/folders/1Izy78nVAclkw8B0uVht_j-bGRaeCerZu?usp=drive_link) jika berkas hilang, berbeda, atau pemilik menyebut pembaruan. Salinan repo yang lolos pemeriksaan dapat dipakai tanpa akses Drive.
3. Ikuti [pedoman wajah, warna, kostum dan pose](references/karakter.md). Pertahankan pria Indonesia 40–50 tahun, kepala chibi, rambut hitam acak, alis cemas, mata cokelat besar, kumis tipis, kemeja putih dengan pulpen, tas gelap dan map CV krem. Jangan jadikan gambar generasi baru sebagai acuan tunggal.
4. Bila kedua gambar tidak terbaca, kerjakan naskah, papan cerita dan salinan teks. Tandai visual menunggu master. Bila acuan berbeda, bedakan versinya dan konfirmasikan sebelum mengganti identitas tokoh.

## Jalankan permintaan

| Permintaan | Tindakan dan hasil |
| --- | --- |
| “Run now Pak Kerjono” atau “buat konten hari ini” | Gunakan tanggal Jakarta. Cari versi kalender yang sesuai. Siapkan tiga konsep berbeda untuk satu hari biasa jika volume tidak ditentukan. Prioritaskan yang bisa didistribusikan ulang. Tandai jam yang lewat, jangan menganggapnya tayang. |
| “Lanjutkan cerita” | Periksa [arsip pembahasan](arsip/obrolan.md), [peta sumber](arsip/sumber.md) dan status. Pilih fase pencari kerja, probation atau karyawan. Pakai kilas balik untuk berpindah waktu. |
| Ide, riset, naskah, caption | Pakai [fungsi tim](references/tim.md) dan [panduan redaksi](references/redaksi.md). Berikan satu konflik, pembuka, eskalasi, lelucon penutup, reaksi, satu ajakan dan kata kunci yang wajar. |
| Gambar, komik, Reel, Grok atau Veo | Ikuti [produksi per format](references/produksi.md), [contoh lengkap](references/contoh.md) dan [contoh prompt Grok](templates/grok.txt). Bedakan keluaran berupa prompt, gambar, dan MP4. Jika diminta membuat aset dan alatnya tersedia, hasilkan berkasnya. |
| Jadwal, mirroring, evaluasi | Ikuti [distribusi dan evaluasi](references/distribusi.md). Mulai dari TikTok, lalu IG Reels dan Shorts. Pisahkan video master dari jumlah publikasi. Gunakan [log KPI](templates/kinerja.csv) pada salinan kerja privat. |
| Jualan | Gunakan [uji produk Lynk.id](references/penjualan.md). Cek produk, harga, tautan dan izin sebelum menulis ajakan transaksi. |
| Audit arsip | Telusuri [inventaris 168 berkas](arsip/inventaris.csv), [kalender lintas versi](arsip/kalender.csv) dan [status Oktober](arsip/status-oktober.csv). Cantumkan kode versi dan ID. |

## Tentukan versi dan cegah duplikasi

- Dahulukan permintaan terbaru pemilik. Gunakan kalender spesifik kanal dan periode yang diminta. Perlakukan arsip sebagai bukti historis. Jangan mengaktifkan ulang sprint lama tanpa arahan.
- Untuk 14–20 Desember 2026, utamakan `TT-7` bila fokusnya mirroring. Lanjutkan `TT-28` mulai 21 Desember hingga 10 Januari 2027. Di luar periode itu, usulkan episode baru dan sebutkan asumsi. Jangan menumpuk dua versi pada tanggal yang sama.
- Cari `versi + id_asli`, lalu periksa judul, situasi, benda pemicu, kalimat akhir dan status terbaru. Hindari menyalin materi yang sudah tayang. Beri ID baru untuk variasi, sebutkan bedanya. Untuk tugas arsip, tampilkan semua kecocokan.
- Gunakan [alat pemeriksaan](scripts/kerjono.py) bila tersedia. Jalankan `python3 scripts/kerjono.py cek` dari root, `hari YYYY-MM-DD` untuk jadwal, `cari "kata"` untuk pencarian, atau `prompt berkas.txt` untuk batas Grok. Bila hanya punya konektor GitHub, baca sumber terkait dan periksa secara manual.

## Serahkan hasil sesuai kebutuhan

Untuk paket lengkap, isikan [format episode](templates/episode.md). Sediakan versi hemat alat dengan gambar statis bergantian jika video bergerak sulit dibuat. Pakai bahasa Indonesia sederhana. Untuk prompt gerak, pakai bahasa Inggris dengan dialog Indonesia. Utamakan format 9 detik, 9:16, 1080 × 1920. Simpan master bersih tanpa watermark.

Cek bentuk tokoh per panel, urutan cerita, keterbacaan tanpa suara, audio yang boleh digunakan, dan kecocokan ajakan dengan isi. Tulis status aktual serta pemeriksaan yang belum dilakukan. Bedakan target 10.000 tayangan dari hasil terukur. Jangan menerbitkan, memasang iklan atau mengubah akses hanya karena draf sudah jadi.

## Rawat arsip

Catat perubahan yang diminta dengan tanggal WIB, permintaan, keputusan, alasan, sumber, versi yang digantikan dan dampak. Simpan catatan publik tanpa data pribadi. Pisahkan usulan baru dari instruksi terdahulu. Jaga indeks historis, lalu tambahkan log produksi baru secara terpisah agar revisi tidak menghapus jejak lama.
