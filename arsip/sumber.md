# Peta sumber, revisi dan batas bukti

Gunakan [inventaris](inventaris.csv) untuk mencari nomor berkas proyek dan [kalender](kalender.csv) untuk mencari versi, ID, tanggal, waktu, format, pilar, topik, status dan mirroring. Nama file dicatat untuk penelusuran. Repo menyertakan salinan gambar master saja dari berkas asli. Indeks tidak memberikan akses ke seluruh berkas privat.

## Cara membaca 583 baris

| Kode | Periode rencana | Baris | Nomor di inventaris dan cakupan |
| --- | --- | ---: | --- |
| IG-SEP-A | 14–30 Sep 2026 | 47 | 2. Kalender awal dengan 17 entri FEED_REELS dan 30 STORIES. |
| IG-SEP-B | 14–30 Sep | 55 | 23 dan 62. Isi biner identik, dihitung satu kali. Memuat 19 Reels, 12 Feed, 24 Story. |
| IG-SEP-C | 17 Sep–3 Okt | 55 | 63. Tanggal digeser, pilihan audio ditambah. |
| IG-OKT-A | 11–31 Okt | 63 | 84. Sebanyak 22 Reels, 13 Feed, 28 Story. Rencana awal Oktober. |
| IG-OKT-B | 11–31 Okt | 140 | 101 dan 155. Ambil status dari MAIN_CONTENT_DETAIL dan STORY_DETAIL pada revisi 155. |
| STUDIO | 7 Nov–6 Des | 90 | 157. Naskah dari content_bank.json dan status tiga contoh pertama dari MANIFEST.json. |
| TT-28 | 14 Des 2026–10 Jan 2027 | 98 | 167. Tab Kalender TikTok, 65 langsung, 16 adaptasi, 17 khusus TikTok. |
| TT-7 | 14–20 Des 2026 | 35 | 168. Tab Jadwal 7 Hari. Semua ditandai bisa dibagikan ke IG dan YouTube, bergantung pada hak dan QC. |

Jumlah ini mencakup versi terdahulu, Story, rencana alternatif dan naskah. Gunakan **versi bersama ID** untuk mengidentifikasi satu baris. Jangan menjumlahkan rencana yang bersaing sebagai beban produksi atau menjumlahkan semua baris sebagai konten unik.

- `TT-7 / PK-001` berarti “Kenalan Pak Kerjono”, pukul 07.00 WIB. `TT-28 / PK-001` berarti “CV pertama”, pukul 07.30 WIB. Keduanya direncanakan tanggal 14 Desember.
- `IG-OKT-A / PK-1014-M2` berarti carousel jawaban interview. `IG-OKT-B / PK-1014-M2` berarti Reel “Apa Kelebihan Bapak?” yang dicatat sudah diunggah.
- Untuk Oktober, versi 155 memuat perubahan 24 sel status dan dua sel caption dibanding 101 di tab konten utama. Ringkasan jadwal tidak mengikuti perubahan ini. Dua konten utama dan satu Story awal dilaporkan sudah tayang. Dua puluh konten utama tambahan ditandai di tab detail. Secara keseluruhan ada 23 sudah diunggah, 3 siap unggah, 1 draf visual dan 113 belum dibuat pada versi ini. [Rincian 27 entri](status-oktober.csv) menampilkan semua selain yang belum dibuat.
- Status, jam dan tanggal diambil sesuai kolom sumber. Slot rencana dapat berbeda dari jam unggah sebenarnya. Kolom kosong dapat berarti tidak berlaku atau belum ada keterangan. `Tidak dicatat` menandai status asal yang kosong.

## Sumber visual dan contoh

Inventaris 168 berkas di folder proyek mencatat 149 PNG, 6 JPG, 9 XLSX, 3 MP4 dan 1 ZIP. Inventaris berdasarkan metadata nama, ukuran dan waktu pembuatan dalam WIB. Beberapa nama memiliki salinan dengan angka di belakangnya. Tidak semua gambar turunan diaudit secara visual.

- Nomor 1 adalah [acuan gambar](../assets/pak-kerjono.png). Folder Drive terpisah memuat satu PNG yang sama dengan berkas tersebut saat pemeriksaan.
- Nomor 156 adalah gambar paket produksi harian. Nomor 157 berisi brief, program, data, aset dan contoh. Nomor 158–166 mencatat MP4 dan sampul, termasuk salinan sampul.
- Contoh video interview 19 Desember dari pembahasan produk digital berada di luar 168 berkas. Catatan [riwayat](obrolan.md) merujuk pada pemeriksaan video tersebut.
- Riwayat chat tersedia sebagian dalam ringkasan dan cuplikan. Untuk bagian yang tidak bisa dipulihkan, gunakan catatan sumber tanpa membuat kutipan atau dialog pengguna baru.

## Cara melanjutkan

Untuk audit, pertahankan indeks historis ini sebagai catatan per 25 Desember 2026. Jika ada revisi, beri versi dan tanggal baru. Catat induk, status berdasarkan sumber terbaru, serta dampaknya pada antrean produksi. Simpan data kinerja akun dan bukti privat di tempat privat. Jalankan pemeriksaan setelah memperbaiki indeks. Ubah angka acuan pemeriksaan hanya ketika cakupan arsip memang diubah dan sumber barunya sudah diperiksa.
