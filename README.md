# ☕ Warkop Walikota

Program kasir sederhana berbasis terminal, dibuat dengan Python sebagai **Tugas Akhir Dasar Pemrograman, Kelompok 4**.

## Fitur

- Menampilkan daftar menu beserta harga dan stok
- Mencatat pesanan dengan validasi kode menu, jumlah, dan stok
- Menghitung diskon, biaya layanan, dan potongan voucher
- Mencetak struk dan menyimpannya ke file laporan
- Menampilkan sisa stok dan laporan harian (tutup kasir)

## Pembagian Tugas

| Anggota | Nama | NIM | Bagian | Fungsi |
|---|---|---|---|---|
| 1 | Moh. Khalifa Irwan | 266250091 | Menu, pemesanan, dan validasi stok | `anggota1_proses_pesanan()` |
| 2 | Salman Alfarizy  | 266250080 | Diskon dan biaya layanan | `anggota2_hitung_diskon_biaya()` |
| 3 | Putri Adelia Asara  | 266250078 | Validasi string voucher | `anggota3_cek_voucher()` |
| 4 | Rahmat Hidayat  | 266250079 | Struk dan File I/O laporan | `anggota4_laporan_harian()` |

Data menu dan program utama `main()` menghubungkan seluruh fungsi di atas.

## Cara Menjalankan

**Kebutuhan:** Python 3. Tidak perlu library tambahan.

1. Clone repositori ini, lalu masuk ke foldernya:
   ```bash
   git clone https://github.com/putriadeiaasara78-ui/ Daspro-Kelompok4-WarkopWalikota.git
   cd [nama-repo]
   ```
2. Jalankan program:
   ```bash
   python main.py
   ```
   Di macOS atau Linux, gunakan `python3 main.py`.

## Cara Menggunakan

| Pilihan | Keterangan |
|---|---|
| 1 | Lihat menu |
| 2 | Transaksi baru |
| 3 | Lihat sisa stok |
| 4 | Tutup kasir (lihat laporan harian) |
| 5 | Keluar |

Untuk transaksi baru: pilih `2`, isi nama pelanggan, masukkan kode menu dan jumlah porsi, ketik `0` jika selesai, lalu masukkan kode voucher (atau tekan Enter jika tidak ada).

## Daftar Menu

| Kode | Menu | Kategori | Harga | Stok Awal |
|---|---|---|---|---|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp 15.000 | 10 |
| 2 | Es Teh Tarik | Minuman Dingin | Rp 12.000 | 8 |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 |
| 4 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 |

## Aturan Transaksi

- **Diskon:** subtotal di atas Rp 60.000 mendapat potongan Rp 10.000 (senilai 1 Jalangkote).
- **Biaya layanan:** Rp 3.000, gratis jika total pesanan 5 porsi atau lebih.
- **Voucher:** potongan Rp 5.000. Kode harus tepat 9 karakter, dengan karakter pertama dan terakhir huruf vokal. Contoh: `A1234567U`.

## Catatan

- Struk disimpan ke `laporan_warkop_walikota.txt`. File ini dibuat otomatis dan isinya terus bertambah setiap program dijalankan.
- Total pendapatan dan stok kembali ke nilai awal setiap program dijalankan ulang.
