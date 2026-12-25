# Desain Pembaruan: Pembuka Amplop Embos "H" & Transisi Tirai Bunga

**Tanggal:** 2026-12-25  
**Dasar Kode:** Commit `6713b37` (`Blush Pastel` + buket *thumbelina* huruf kapital **`HIKMAHAMALIA`** `Cerah` dengan optimasi 3-tier HP)

## Ringkasan Keputusan (Disetujui Pengguna)
1. **Pembuka Amplop Krem Mungil dengan Embos Inisial `H` (Gaya No. 2):**
   - Mengganti titik cahaya awal pada `#intro-overlay` menjadi amplop krem bertutup terbuka dengan ilustrasi bunga cat air pastel yang mengintip lembut di dalam saku amplop.
   - Di tengah saku depan amplop terdapat monogram **`H`** bergaya *embos/letterpress* tipis berwarna mawar hangat dalam lingkaran garis halus, lengkap dengan teks tipis `"ketuk untuk membuka"`.
2. **Transisi Tirai Bunga Cat Air (`@flowers_the_bloom`):**
   - Saat diketuk, amplop membuka lalu kumpulan bunga cat air realistis (dari aset WebP terkompresi `560×560` yang tertanam di `index.html`) mengembang menyebar hingga menutup layar penuh lebih dulu agar buket tidak mengintip sebelum waktunya.
   - Setelah layar tertutup penuh (~1,22 detik), buket huruf **`HIKMAHAMALIA`** mulai mekar bertahap dari bawah sementara tirai bunga memudar lembut seperti kabut.
3. **Mempertahankan 100% Fitur Produksi `6713b37`:**
   - Latar *Blush Pastel* adaptif waktu (*morning/sunset/night*), warna *Cerah*, profil 3-tier (*entry/mid/flagship*) + *stamp queue* + *auto-fallback* FPS, lagu `assets/music.mp3` dengan *auto-stop* saat pindah tab/keluar, *pinch-to-zoom* & geser, jejak huruf berkilau, kelopak huruf jatuh, *auto-hide HUD*, serta pilihan unduh wallpaper 2K polos (**HP `1440×2560`** & **Desktop `2560×1440`**).
   - Tombol **Ulangi mekar** mengulang mekar buket secara langsung tanpa mengembalikan amplop pembuka.

## Pendekatan Teknis
- **Aset tirai tertanam WebP (`VEIL_B64`, ~74,5 KB):** dipilih dibanding kurva cat air 2D atau banyak file gambar eksternal agar tekstur kelopak tetap nyata ala `@flowers_the_bloom`, zero extra network request di Vercel, dan tetap ringan di HP *entry-level* (jumlah awan tepi dikurangi pada profil *entry* sambil menjaga cakupan penuh layar).
