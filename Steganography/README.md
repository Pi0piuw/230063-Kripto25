# Steganografi Metode LSB

### Identitas
- **Nama**   : Shofy Aliya  
- **NPM**    : 140810230063  

---

## 📌 Alur Program

Program ini mengimplementasikan **Steganografi teks menggunakan metode LSB (Least Significant Bit)** dengan dua menu utama: **Encode (menyembunyikan pesan)** dan **Decode (mengambil pesan)**.

### 1. Encode Pesan
1. User memilih menu `1. Encode Pesan`.
2. Program meminta path gambar cover (`.png` atau `.bmp`).
3. User memasukkan pesan rahasia yang ingin disembunyikan.
4. User menentukan nama file hasil encode (Contoh: `hasil_encode`).
5. Program akan:
    - Mengonversi setiap karakter pesan menjadi bit biner.
    - Menyisipkan bit-bit pesan ke **bit paling tidak signifikan (LSB)** dari setiap piksel gambar.
6. Gambar hasil encode disimpan dengan nama `<nama_file>.png`.
7. Progam menampilkan pesan:
    ✅ Pesan berhasil disembunyikan di <nama_file>.png

### 2. Decode Pesan
1. User memilih menu `2. Decode Pesan`.  
2. Program meminta path gambar hasil stego (misal: `hasil_encode.png`).  
3. Program membaca setiap bit LSB dari piksel gambar.  
4. Bit-bit tersebut dikonversi kembali menjadi karakter teks.  
5. Program menampilkan pesan tersembunyi.

### 3. Keluar Program
- Jika user memilih menu selain `1` atau `2`, program akan berhenti secara otomatis.

---

## Contoh Hasil Running
## Encode
![Screenshot Running Program](Screenshot_Encode.png)

## Decode
![Screenshot Running Program](Screenshot_Decode.png)