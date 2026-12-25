# For You — Buket Bunga Huruf HIKMAH AMALIA

Halaman web interaktif bernuansa *Blush Pastel* yang diawali **Amplop Krem Mungil embos inisial `H`**, dilanjutkan transisi tirai bunga cat air pastel, lalu mekar menjadi buket bunga *thumbelina* yang tersusun dari ribuan huruf kapital acak nama **`HIKMAHAMALIA`**.

## Struktur Folder
- `index.html` — halaman web utama (mandiri, tanpa library/CDN eksternal).
- `assets/music.mp3` — lagu instrumental latar (diputar otomatis dengan *fade-in* saat amplop diketuk, dan otomatis berhenti saat tab ditinggalkan).
- `assets/source_bouquet.jpg` — foto buket sumber asli.
- `assets/bouquet_cutout.webp` — potongan buket transparan bersih & tajam hasil preprocessing.
- `scripts/prepare_bouquet.py` — skrip Python untuk mengulang pemotongan & penajaman foto lalu menanamkannya ke `index.html`.

## Fitur
- Pembuka **Amplop Krem Mungil** dengan embos monogram **`H`** & **transisi tirai bunga cat air** yang memudar halus sebelum buket mekar, disertai lagu latar *fade-in* & *loop*.
- **Auto-stop audio** bersih saat keluar web atau berpindah tab/aplikasi (`visibilitychange` / `pagehide`).
- **Cahaya bernapas mengikuti irama lagu** (*Audio-Reactive Glow* saat dijalankan via HTTP/HTTPS; *fallback* napas lembut otomatis di protokol `file://`).
- **Suasana *Blush Pastel* sesuai jam lokal** (Pagi/Siang: *Ivory Blush*, Sore: *Romantic Rose*, Malam: *Twilight Lavender Blush*).
- **Kelopak/huruf jatuh sangat pelan** dari bagian atas buket & **jejak huruf berkilau** sesuai warna kelopak saat diusap atau diketuk.
- **Zoom & geser halus** (*pinch-to-zoom* di HP, *scroll*/*double-click* di laptop).
- **Optimasi otomatis 3 kelas HP** (*entry-level*, *mid-range*, *flagship*) dengan *stamp queue* berbudget waktu, *cache* aura/bayangan, serta *auto-fallback* FPS untuk Safari iOS.
- **Ikon kontrol otomatis memudar** setelah 3,2 detik layar didiamkan (musik, ulangi mekar, simpan wallpaper 2K: pilihan **HP `1440×2560`** atau **Desktop `2560×1440`** PNG polos).

## Cara Menjalankan
1. **Lokal cepat:** klik dua kali `index.html` di browser (atau jalankan server lokal `py -m http.server 8000` lalu buka `http://localhost:8000` agar fitur *audio-reactive glow* aktif penuh).
2. **Ganti musik:** timpa file `assets/music.mp3` dengan file MP3 pilihanmu.
3. **Proses ulang foto buket:** jalankan:
   ```powershell
   py scripts/prepare_bouquet.py --embed
   ```

> **Catatan:** Karena `assets/music.mp3` adalah file audio berhak cipta, sebaiknya halaman web ini hanya dibagikan secara pribadi.
