# Desain: Halaman Web Buket Bunga Huruf "HIKMAH AMALIA"

**Tanggal:** 2026-12-24  
**Ukuran pekerjaan:** Kecil–Menengah (1 skrip persiapan aset sekali pakai + 1 halaman web statis responsif siap buka/deploy)

## Tujuan & Makna
Hadiah halaman web interaktif yang hangat, halus, dan personal untuk **Hikmah Amalia**—perempuan yang paling dikagumi pengguna setelah ibunya. Terinspirasi dari video TikTok animasi buket bunga huruf di latar hitam pekat, dibuat memakai foto buket bunga *thumbelina* pilihan pengguna yang seluruh bagiannya tersusun dari huruf kapital acak nama **`HIKMAHAMALIA`**.

## Tujuan Utama (Goals)
- Menampilkan buket bunga *thumbelina* dari foto asli pengguna (`480×638` px) dengan kursi kayu dan sudut lantai oranye terhapus bersih, lalu ditajamkan agar batas kelopak dan lipatan kertas menonjol.
- Membentuk buket dari ribuan huruf kapital **acak** yang diambil strictly dari **`HIKMAHAMALIA`** dengan warna asli bunga yang diperkuat agar bercahaya di atas latar hitam pekat (`#000000`).
- Menghadirkan pengalaman membuka hadiah yang berkesan dengan 5 fitur pilihan pengguna:
  1. **Pembuka "Ketuk untuk Membuka" (*Tap-to-Bloom*):** titik cahaya lembut berdenyut di tengah layar hitam; ketukan pertama membuka animasi mekar sekaligus membuka izin suara browser untuk musik.
  2. **Cubit-untuk-Zoom (*Pinch-to-Zoom*) & geser halus:** cubit/geser di layar HP (serta scroll/seret di laptop) agar penerima bisa mendekat sendiri dan menemukan huruf namanya di tiap kelopak.
  3. **Jejak huruf berkilau saat diusap/diketuk:** mengusap bunga menyalakan pendar sesuai warna kelopak asli di titik itu dan melepaskan huruf-huruf kecil `HIKMAHAMALIA` yang melayang naik; ketukan memberi letupan kilau lembut.
  4. **Musik instrumental lembut:** melodi lembut berulang yang mulai berbunyi saat pembukaan (*Tap-to-Bloom*), dilengkapi tombol *mute/unmute* sangat kecil & samar di pojok layar.
  5. **Simpan sebagai Wallpaper HP (PNG tajam):** tombol unduh kecil & samar untuk mengekspor potret buket **`HIKMAHAMALIA`** resolusi tinggi (rasio potret wallpaper HP, `1080×1920` px) polos tanpa ikon UI dan tanpa watermark teks.
  6. **Cahaya bernapas mengikuti irama lagu (*Audio-Reactive Glow*):** `AnalyserNode` Web Audio membaca dinamika lembut dari `assets/music.mp3` untuk menggerakkan denyut aura cahaya hangat di belakang buket (dan sedikit kilau halus pada percikan); bila browser membatasi analisa audio pada protokol lokal (`file://`), otomatis jatuh ke denyut napas lembut tanpa memutus pemutaran lagu.
  7. **Ikon otomatis memudar (*Auto-Hide HUD*):** setelah bunga mekar penuh, ketiga ikon kontrol di pojok kanan bawah otomatis memudar tipis setelah ~3,2 detik tanpa interaksi dan muncul lagi saat layar disentuh/kursor digerakkan.
  8. **Efek miring halus di HP (*Gyroscope Parallax*):** mendengarkan `deviceorientation` secara halus sehingga memiringkan HP menggeser buket dan lapisan percikan dengan kedalaman berbeda (termasuk izin iOS Safari `requestPermission()` yang dipanggil aman di dalam ketukan `"ketuk untuk membuka"`, serta nonaktif mulus di desktop/perangkat tanpa sensor).
  9. **Kelopak/huruf jatuh sangat pelan (*Falling Petals*):** sesekali (kira-kira 1 setiap 3–5 detik setelah mekar selesai), satu huruf kapital kecil `HIKMAHAMALIA` berwarna asli bunga lepas perlahan dari bagian atas buket dan melayang turun berputar tenang seperti kelopak yang gugur alami.
  10. **Suasana aura sesuai waktu (*Time-of-Day Aura*):** warna aura cahaya lembut di belakang buket (dan rona latar sangat halus) otomatis menyesuaikan jam lokal perangkat saat dibuka:
      - `05:00–15:00` (Pagi/Siang): *Champagne Gold* hangat.
      - `15:00–18:00` (Sore): *Sunset Peach* & mawar hangat.
      - `18:00–05:00` (Malam): *Midnight Lavender* dengan sentuhan amber.
- Performa halus (60 FPS) di HP maupun laptop lewat *caching* kanvas resolusi tinggi begitu animasi mekar selesai.

## Di Luar Cakupan (Non-Goals)
- Tidak menambahkan kartu pesan/amplop rahasia, teks ucapan besar, watermark pada wallpaper, fitur tekan lama (*long-press* kumpul cahaya), kartu pratinjau link WhatsApp/OG custom, atau HUD ala TikTok (`@handle`, hitungan bunga, slider kontrol).
- Tidak menyediakan fitur unggah/ganti foto langsung di browser.
- Tidak memakai WebGL/Three.js 3D atau backend/database.

## Hal yang Harus Dihindari (Anti-Goals)
- Sisa warna cokelat kursi kayu atau lantai oranye muncul di tepi bunga/kertas.
- Tampilan ramai penuh tombol/slider yang merusak suasana hadiah.
- Musik berbunyi kasar, terlalu keras, atau gagal dimatikan dengan satu ketukan.
- Lag saat mengusap bunga atau melakukan *pinch-to-zoom* di HP.
- Gambar wallpaper hasil unduhan terpotong atau ikut merekam ikon kontrol layar.

## Pendekatan yang Dipertimbangkan (Approaches)
1. **Canvas 2D statis + pemotongan foto rapi sekali di awal (Dipilih)**
   - Foto dipotong bersih dan ditajamkan (`unsharp` + CLAHE lokal) sekali memakai Python (`OpenCV`/`Pillow`).
   - Halaman web murni HTML + CSS + Vanilla JS (Canvas 2D + Web Audio API) tanpa framework/bundler.
   - *Trade-off:* Sangat ringan, tajam, 60 FPS di HP, mudah dikirim sebagai satu file/folder atau di-deploy ke Vercel/GitHub Pages; jika nanti ingin ganti foto, skrip persiapan dijalankan ulang.
2. **WebGL / Three.js 3D**
   - Partikel 3D dengan *bloom* GPU.
   - *Trade-off:* Lebih berat, bergantung library eksternal, dan kedalaman 3D dari foto 2D hanya perkiraan.
3. **Proses hapus latar langsung di browser (JS)**
   - Foto asli diproses otomatis oleh browser.
   - *Trade-off:* Rawan menyisakan bercak cokelat kursi di sekitar bunga kiri bawah dan kertas putih, serta lebih lambat dibuka di HP.

## Keputusan Desain & Usulan Default
- **Telah dipilih pengguna:**
  - Foto buket: `media_1798123514369_90948794.jpg` (potongan bersih tanpa kursi & lantai).
  - Susunan & gaya huruf: **Acak**, **Huruf Kapital** dari **`HIKMAHAMALIA`**.
  - Murni bunga (tanpa kartu pesan tambahan / tanpa opsi no. 5).
  - Fitur aktif: Pembuka ketuk (**1**), *Pinch-to-zoom* (**2**), Jejak huruf berkilau (**3**), Musik lembut dari file MP3 pengguna (**4**), Simpan wallpaper polos (**6**), Cahaya ikut irama lagu (**Audio-Reactive**), Ikon otomatis memudar (**Auto-Hide HUD**), *Gyroscope Parallax* di HP, Kelopak/huruf jatuh sangat pelan, dan Suasana aura sesuai waktu (**Pagi/Siang · Sore · Malam**).
- **Usulan saya (silakan koreksi saat meninjau):**
  - **Kedalaman Foto:** `32%` (bayangan lembut kelopak asli di belakang huruf sehingga bentuk bunga tajam dari jauh dan penuh huruf `HIKMAHAMALIA` saat di-zoom).
  - **Kerapatan Huruf:** `Ultra` (~13.000–15.000 huruf dengan susunan *hex stagger* agar kelopak rapat tanpa lubang kosong).
  - **Sumber Musik (Fitur #4):** File instrumental MP3 milik pengguna sendiri (`WhatsApp_Audio_2026-12-24_at_22.22.28.mpeg`, 0,91 MB, format MP3 valid) yang disalin ke `assets/music.mp3`. Diputar otomatis dengan *fade-in* lembut saat `"ketuk untuk membuka"` diketuk, `loop` halus, dan tombol *mute/unmute* samar di pojok layar. *(Catatan: untuk penggunaan/pembagian pribadi saja sesuai hak cipta audio.)*
  - **Teks pembuka:** sangat tipis di bawah titik cahaya awal — `"ketuk untuk membuka"` — lalu memudar hilang total setelah diketuk.
  - **Ikon utilitas samar di pojok bawah/atas** (muncul lembut *setelah* bunga selesai mekar, opasitas rendah agar tidak mengganggu): tombol **Suara (mute/unmute)**, **Ulangi Mekar**, dan **Unduh Wallpaper** (+ klik/tap `Reset Zoom` otomatis saat ter-zoom).
  - **Pengemasan:** Folder statis rapi di `d:\Project\HER` berisi `index.html` (aset potongan buket WebP tertanam langsung di dalamnya), `assets/music.mp3` (audio terpisah agar *caching* cepat & tetap bisa dibuka langsung via `index.html` maupun hosting Vercel/GitHub Pages), dan `scripts/prepare_bouquet.py` agar mudah diulang bila nanti ganti foto.

## Diserahkan ke Implementer
- Memastikan *fade-in* audio dan *loop* `assets/music.mp3` mulus setelah ketukan pembuka serta tidak memblokir animasi bila audio gagal dimuat.
- Memastikan *Audio-Reactive Glow*, *Auto-Hide HUD*, dan *Gyroscope Parallax* masing-masing memiliki *graceful fallback* bila perangkat/browser tidak mendukung atau membatasi izin.
- Menyetel batas *zoom* (mis. `1×` s.d. `4×`), *inertia* geser saat ter-zoom, serta komposisi margin buket saat ekspor wallpaper `1080×1920`.
- Memastikan seluruh interaksi (pembuka ketuk, *pinch-to-zoom* 2 jari, usap jejak huruf, musik, ulangi mekar, unduh wallpaper) bekerja baik di ukuran layar desktop maupun mobile (~360px).
