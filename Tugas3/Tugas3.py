# Nama     : Shofy Aliya
# NPM      : 140810230063
# Program  : Vigenere Cipher dan Elgamal

# =========================
# VIGENERE CIPHER
# =========================
def vigenere_encrypt(plain_text, key):
    cipher_text = ""
    key = key.upper()
    plain_text = plain_text.upper()
    key_length = len(key)
    for i, char in enumerate(plain_text):
        if char.isalpha():
            shift = ord(key[i % key_length]) - ord('A')
            cipher_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            cipher_text += cipher_char
        else:
            cipher_text += char
    return cipher_text


def vigenere_decrypt(cipher_text, key):
    plain_text = ""
    key = key.upper()
    cipher_text = cipher_text.upper()
    key_length = len(key)
    for i, char in enumerate(cipher_text):
        if char.isalpha():
            shift = ord(key[i % key_length]) - ord('A')
            plain_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            plain_text += plain_char
        else:
            plain_text += char
    return plain_text


# =========================
# ELGAMAL CIPHER
# =========================
# Extended Euclidean Algorithm untuk cari invers modular
def egcd(a, b):
    if a == 0:
        return b, 0, 1
    g, y, x = egcd(b % a, a)
    return g, x - (b // a) * y, y


def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('Tidak ada invers modular')
    else:
        return x % m


def generate_keys(p, g, x):
    y = pow(g, x, p)
    return p, g, y, x


def elgamal_encrypt(m, p, g, y, k):
    a = pow(g, k, p)
    b = (m * pow(y, k, p)) % p
    return a, b


def elgamal_decrypt(a, b, p, x):
    s = pow(a, x, p)
    s_inv = modinv(s, p)
    m = (b * s_inv) % p
    return m

# =========================
# TEKS ↔ ANGKA UNTUK ELGAMAL
# =========================
def text_to_numbers(text):
    text = text.upper()
    return [ord(c) - ord('A') for c in text if c.isalpha()]


def numbers_to_text(numbers):
    return ''.join(chr(n + ord('A')) for n in numbers)


# =========================
# MAIN MENU
# =========================
def main():
    while True:
        print("\n===== MENU KRIPTOGRAFI =====")
        print("1. Vigenere Cipher")
        print("2. ElGamal")
        print("3. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            print("\n--- Vigenere Cipher ---")
            teks = input("Masukkan teks: ")
            key = input("Masukkan key: ")
            mode = input("Enkripsi / Dekripsi (e/d): ").lower()
            if mode == "e":
                hasil = vigenere_encrypt(teks, key)
                print("Hasil Enkripsi:", hasil)
            else:
                hasil = vigenere_decrypt(teks, key)
                print("Hasil Dekripsi:", hasil)

        elif pilihan == "2":
            print("\n--- ElGamal ---")
            print("(Gunakan angka prima kecil agar mudah)\n")
            p = int(input("Masukkan bilangan prima p: "))
            g = int(input("Masukkan generator g: "))
            x = int(input("Masukkan private key x (< p): "))
            p, g, y, x = generate_keys(p, g, x)
            print(f"Public Key: (p={p}, g={g}, y={y})")
            print(f"Private Key: x={x}")

            mode = input("Enkripsi / Dekripsi (e/d): ").lower()

            if mode == "e":
                teks = input("Masukkan pesan (huruf A-Z): ")
                pesan_angka = text_to_numbers(teks)
                k = int(input("Masukkan k (bilangan acak < p): "))
                hasil_cipher = []
                for m in pesan_angka:
                    a, b = elgamal_encrypt(m, p, g, y, k)
                    hasil_cipher.append((a, b))
                print("Ciphertext:", hasil_cipher)
            else:
                ciphertext = input("Masukkan ciphertext dalam format [(a1,b1),(a2,b2),...]: ")
                ciphertext = eval(ciphertext)
                hasil_plain = []
                for (a, b) in ciphertext:
                    m = elgamal_decrypt(a, b, p, x)
                    hasil_plain.append(m)
                teks = numbers_to_text(hasil_plain)
                print("Hasil Dekripsi:", teks)

        elif pilihan == "3":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()