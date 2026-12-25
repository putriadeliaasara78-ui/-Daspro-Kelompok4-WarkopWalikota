# ======================================================
# TUGAS AKHIR - DASAR PEMROGRAMAN
# KELOMPOK 4 - WARKOP WALIKOTA
# Anggota:
# 1. Moh. Khalifa Irwan - NIM: 266250091
# 2. Salman Alfarizy - NIM: 266250080
# 3. Putri Adelia Asara - NIM: 266250078
# 4. Rahmat Hidayat - NIM: 266250079
# ======================================================

Adelia membuat data menu
kode_menu = [1, 2, 3, 4]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]

Adelia membuat riwayat transaksi harian
riwayat_struk = []
total_pendapatan = 0

Pembuat: Moh. Khalifa Irwan
def khalifa_proses_pesanan():
    # Tampilkan menu dulu
    print("\n===== MENU WARKOP WALIKOTA =====")
    i = 0
    while i < len(kode_menu):
        print(str(kode_menu[i]) + ". " + nama_menu[i] + " | " + kategori_menu[i] + " | Rp " + str(harga_menu[i]) + " | Stok: " + str(stok_menu[i]))
        i = i + 1
    print("0. Selesai Pesan")

Khalifa mrmbuat List pesanan pelanggan ini (paralel)
    pesanan_kode = []
    pesanan_jumlah = []

    while True:
        pilih = input("\nPilih kode menu (0 = selesai): ")
        if pilih == "0":
            break

  Khalifa membuat Cek kode valid atau tidak
        idx = -1
        j = 0
        while j < len(kode_menu):
            if pilih == str(kode_menu[j]):
                idx = j
            j = j + 1

        if idx == -1:
            print("Kode tidak ada! Coba lagi.")
            continue

        
        jumlah_str = input("jumlah porsi" + nama_memu[idx] + ": ")

        khalifa membuat Validasi angka sederhana (tanpa try-except)
        if jumlah_str == "" or jumlah_str.isdigit() == False:
            print("Jumlah harus angka!")
            continue

        jumlah = int(jumlah_str)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            continue

        if jumlah > stok_menu[idx]:
            print("Stok tidak cukup! Sisa stok: " + str(stok_menu[idx]))
            continue
Khalifa membuat Kurangi stok real-time + simpan pesanan
        stok_menu[idx] = stok_menu[idx] - jumlah
        pesanan_kode.append(idx)
        pesanan_jumlah.append(jumlah)
        print("Ditambahkan: " + nama_menu[idx] + " x " + str(jumlah))

    return pesanan_kode, pesanan_jumlah

‎Salman membuat Fungsi Diskon & Biaya Varian Kelompok 4
‎Pembuat: Salman Alfarizy
‎def Salman_hitung_diskon_biaya(subtotal, total_porsi):
‎    diskon = 0
‎    keterangan_diskon = "Tidak ada diskon"
Salman membuat fungsi Gratis 1 Jalangkote jika subtotal > 60000
‎    if subtotal > 60000:
‎        diskon = 10000
‎        keterangan_diskon = "Gratis 1 Jalangkote (Rp 10.000)"
Salman membuat fungsi aturan biaya layanan 
‎    biaya_layanan = 3000
‎    keterangan_biaya = "Biaya Layanan Rp 3.000"
‎    if total_porsi >= 5:
‎        biaya_layanan = 0
‎        keterangan_biaya = "Biaya Layanan GRATIS (porsi >= 5)"
return diskon, keterangan_diskon, biaya_layanan, keterangan_biaya

ANGGOTA 3 - Fungsi Validasi String Voucher Kelompok 4
Pembuat: Putri Adelia Asara
def Adelia_cek_voucher(kode_voucher):
    Aturan: panjang tepat 9, huruf ke-1 dan terakhir wajib vokal
    if len(kode_voucher) != 9:
        return False

    huruf_pertama = kode_voucher[0]
    huruf_terakhir = kode_voucher[8]
    vokal = "AIUEO"

    cek_pertama = False
    cek_terakhir = False

    k = 0
    while k < len(vokal):
        if huruf_pertama == vokal[k]:
            cek_pertama = True
        if huruf_terakhir == vokal[k]:
            cek_terakhir = True
        k = k + 1

    if cek_pertama == True and cek_terakhir == True:
        return True
    else:
        return False
#rahmat hidayat - Fungsi Struk & File I/O Laporan
# Pembuat: Rahmat Hidayat
def Rahmat_laporan_harian(nama_pelanggan, pesanan_kode, pesanan_jumlah, subtotal, diskon, ket_diskon, potongan_voucher, biaya_layanan, ket_biaya, total_bayar):
    global total_pendapatan
    print("\n========== STRUK WARKOP WALIKOTA ==========")
    print("Pelanggan: " + nama_pelanggan)
    print("--------------------------------------------")

    i = 0
    while i < len(pesanan_kode):
        idx = pesanan_kode[i]
        jumlah = pesanan_jumlah[i]
        total_item = harga_menu[idx] * jumlah
        print(nama_menu[idx] + " x " + str(jumlah) + " = Rp " + str(total_item))
        i = i + 1

    print("--------------------------------------------")
    print("Subtotal          : Rp " + str(subtotal))
    print("Diskon            : -Rp " + str(diskon) + " (" + ket_diskon + ")")
    print("Voucher           : -Rp " + str(potongan_voucher))
    print("Biaya             : +Rp " + str(biaya_layanan) + " (" + ket_biaya + ")")
    print("TOTAL BAYAR       : Rp " + str(total_bayar))
    print("============================================")
    
#rahmat hidaya - Simpan ke file (mode 'a')
    teks_struk = "Pelanggan: " + nama_pelanggan + " | Total: Rp " + str(total_bayar) + "\n"
    file_laporan = open("laporan_warkop_walikota.txt", "a")
    file_laporan.write(teks_struk)
    file_laporan.close()

    riwayat_struk.append(teks_struk)
    total_pendapatan = total_pendapatan + total_bayar

#rahmat hidayat - PROGRAM UTAMA - MENU
def main():
    print("SELAMAT DATANG DI WARKOP WALIKOTA - KELOMPOK 4")

    while True:
        print("\n===== MENU UTAMA =====")
        print("1. Lihat Menu")
        print("2. Pesan / Transaksi Baru")
        print("3. Lihat Sisa Stok")
        print("4. TUTUP KASIR (Lihat Laporan Harian)")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            k = 0
            print("\n--- DAFTAR MENU ---")
            while k < len(kode_menu):
                print(str(kode_menu[k]) + ". " + nama_menu[k] + " - Rp " + str(harga_menu[k]) + " - Stok " + str(stok_menu[k]))
                k = k + 1

        elif pilihan == "2":
            nama = input("\nNama pelanggan: ")
            if nama == "":
                print("Nama tidak boleh kosong!")
                continue

            pesanan_kode, pesanan_jumlah = anggota1_proses_pesanan()

            if len(pesanan_kode) == 0:
                print("Tidak ada pesanan, kembali ke menu utama.")
                continue
                #rahmat hidayat - Hitung subtotal & total porsi
            subtotal = 0
            total_porsi = 0
            p = 0
            while p < len(pesanan_kode):
                idx = pesanan_kode[p]
                #rahmat hidayat - Cek voucher
            kode_voucher = input("Masukkan kode voucher (Enter jika tidak ada): ")
            potongan_voucher = 0
            if kode_voucher != "":
                valid = anggota3_cek_voucher(kode_voucher)
                if valid == True:
                    potongan_voucher = 5000
                    print("Voucher VALID! Potongan Rp 5.000")
                else:
                    print("Voucher TIDAK VALID! Syarat: 9 char, huruf pertama & terakhir vokal.")
                    print("Contoh valid: A1234567U / EXXXXXXXO")

            total_bayar = subtotal - diskon - potongan_voucher + biaya_layanan

            anggota4_laporan_harian(nama, pesanan_kode, pesanan_jumlah, subtotal, diskon, ket_diskon, potongan_voucher, biaya_layanan, ket_biaya, total_bayar)

        elif pilihan == "3":
            print("\n--- SISA STOK ---")
            s = 0
            while s < len(kode_menu):
                print(nama_menu[s] + " : " + str(stok_menu[s]) + " porsi")
                s = s + 1

        elif pilihan == "4":
            print("\n===== TUTUP KASIR - LAPORAN HARIAN =====")
            print("Total Pendapatan Hari Ini: Rp " + str(total_pendapatan))
            print("--- Isi file laporan_warkop_walikota.txt ---")
            file_baca = open("laporan_warkop_walikota.txt", "a")
            file_baca.close()
            file_baca = open("laporan_warkop_walikota.txt", "r")
            isi = file_baca.read()
            print(isi)
            file_baca.close()
            print("Terima kasih, shift selesai!")

        elif pilihan == "5":
            print("Keluar dari program. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid!")

main()
                subtotal = subtotal + (harga_menu[idx] * pesanan_jumlah[p])
                total_porsi = total_porsi + pesanan_jumlah[p]
                p = p + 1
                #rahmat hidayat - Hitung diskon & biaya
            diskon, ket_diskon, biaya_layanan, ket_biaya = anggota2_hitung_diskon_biaya(subtotal, total_porsi)
