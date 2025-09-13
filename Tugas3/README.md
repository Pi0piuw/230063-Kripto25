# Vigenère Cipher & ElGamal

### Identitas
- **Nama**   : Shofy Aliya  
- **NPM**    : 140810230063  

---

## 📌 Alur Program

Program ini mengimplementasikan **Vigenère Cipher** dan **ElGamal** dengan menu utama: **Enkripsi** dan **Dekripsi**.

### 1. Vigenère Cipher
1. User memilih menu `1. Vigenere Cipher`.
2. Masukkan teks (plaintext atau ciphertext).
3. Masukkan key (kata kunci berupa huruf).
4. Pilih mode `e` untuk enkripsi atau `d` untuk dekripsi.
5. Program menggeser huruf sesuai key (mod 26).
6. Hasil ditampilkan dalam bentuk ciphertext (jika enkripsi) atau plaintext (jika dekripsi).

### 2. ElGamal
1. User memilih menu `2. ElGamal`.
2. Masukkan bilangan prima `p` dan generator `g`.
3. Masukkan private key `x`.  
   - Program menghitung public key `y = g^x mod p`.
4. Pilih mode `e` untuk enkripsi atau `d` untuk dekripsi.

#### Enkripsi:
1. Masukkan pesan (plaintext berupa huruf A–Z).  
2. Program mengubah huruf → angka (A=0, ..., Z=25).  
3. Masukkan bilangan acak `k`.  
4. Untuk setiap angka `m`:
   - Hitung `a = g^k mod p`.  
   - Hitung `b = m * y^k mod p`.  
5. Ciphertext ditampilkan sebagai pasangan `(a, b)` untuk tiap huruf.

#### Dekripsi:
1. Masukkan ciphertext dalam format `[(a1, b1), (a2, b2), ...]`.  
2. Untuk setiap pasangan `(a, b)`:
   - Hitung `s = a^x mod p`.  
   - Cari invers modular `s^-1 mod p`.  
   - Pulihkan `m = b * s^-1 mod p`.  
3. Program mengubah angka hasil dekripsi → huruf.  
4. Tampilkan kembali plaintext.

### 3. Keluar
- User memilih menu `3. Keluar` → program berhenti.

---

## Contoh Hasil Running
## Enkripsi:
![Screenshot Running Program](Screenshot_Encrypt.png)

## Dekripsi:
![Screenshot Running Program](Screenshot_Decrypt.png)
