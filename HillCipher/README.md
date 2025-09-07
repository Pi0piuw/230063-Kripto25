# Hill Cipher

### Identitas
- **Nama**   : Shofy Aliya  
- **NPM**    : 140810230063  

---

## 📌 Alur Program

Program ini mengimplementasikan **Hill Cipher** dengan tiga fitur utama: **Enkripsi**, **Dekripsi**, dan **Cari Key**.

### 1. Enkripsi
1. User memilih menu `1. Enkripsi`.
2. Masukkan ukuran matriks kunci \(n \times n\).
3. Input elemen-elemen matriks kunci (dipisahkan dengan spasi).
4. Masukkan plaintext (huruf A–Z).
5. Plaintext diubah menjadi angka (A=0, B=1, ..., Z=25).
6. Plaintext dibagi ke dalam blok sesuai ukuran matriks kunci.
7. Setiap blok dikalikan dengan matriks kunci (mod 26).
8. Hasil dikonversi kembali ke huruf → menghasilkan ciphertext.

### 2. Dekripsi
1. User memilih menu `2. Dekripsi`.
2. Masukkan ukuran matriks kunci \(n \times n\).
3. Input matriks kunci (sama seperti pada enkripsi).
4. Masukkan ciphertext.
5. Program menghitung invers matriks kunci (mod 26).
6. Ciphertext dibagi ke dalam blok sesuai ukuran matriks.
7. Setiap blok dikalikan dengan matriks kunci invers (mod 26).
8. Hasil dikonversi ke huruf → menghasilkan plaintext.

### 3. Cari Key
1. User memilih menu `3. Cari Key`.
2. Masukkan plaintext dan ciphertext yang sudah diketahui pasangannya.
3. Program membentuk matriks plaintext (P) dan ciphertext (C).
4. Hitung invers dari matriks plaintext (P⁻¹).
5. Hitung matriks kunci:  
   \[
   K = C \times P^{-1} \ (\text{mod } 26)
   \]
6. Tampilkan matriks kunci hasil perhitungan.

### 4. Keluar
- User memilih menu `4. Keluar` → program berhenti.

---

## Contoh Hasil Running
![Screenshot Running Program](Screenshot.png)