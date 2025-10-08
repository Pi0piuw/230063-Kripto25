from PIL import Image

# ===================================
# ENCODE: Menyisipkan pesan ke gambar
# ===================================
def encode_message(cover_path, message, output_path):
    img = Image.open(cover_path).convert('RGB')
    encoded = img.copy()
    width, height = img.size
    pixels = encoded.load()

    # Ubah pesan ke biner dan tambahkan tanda akhir
    binary_message = ''.join(format(ord(char), '08b') for char in message)
    binary_message += '1111111111111110'  # tanda akhir pesan

    data_index = 0
    data_length = len(binary_message)

    for y in range(height):
        for x in range(width):
            pixel = list(pixels[x, y])
            for i in range(3):  # R, G, B
                if data_index < data_length:
                    pixel[i] = (pixel[i] & ~1) | int(binary_message[data_index])
                    data_index += 1
            pixels[x, y] = tuple(pixel)
            if data_index >= data_length:
                break
        if data_index >= data_length:
            break

    encoded.save(output_path, format='PNG')
    print(f"✅ Pesan berhasil disembunyikan di {output_path}")


# ===================================
# DECODE: Mengambil pesan dari gambar
# ===================================
def decode_message(stego_path):
    img = Image.open(stego_path).convert('RGB')
    pixels = img.load()
    width, height = img.size

    binary_data = ''

    for y in range(height):
        for x in range(width):
            for value in pixels[x, y]:
                binary_data += str(value & 1)

    # Cari tanda akhir pesan
    end_marker = binary_data.find('1111111111111110')
    if end_marker != -1:
        binary_data = binary_data[:end_marker]

    # Ubah biner ke karakter ASCII
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_message = ''.join(chr(int(b, 2)) for b in all_bytes if len(b) == 8)

    print(f"📜 Pesan tersembunyi: {decoded_message}")


# ===================================
# MAIN PROGRAM
# ===================================
if __name__ == "__main__":
    print("=== PROGRAM STEGANOGRAFI (METODE LSB) ===")
    print("1. Encode Pesan")
    print("2. Decode Pesan")

    choice = input("Pilih menu (1/2): ")

    if choice == '1':
        cover = input("Masukkan path gambar cover (.png/.bmp): ")
        message = input("Masukkan pesan rahasia: ")

        # === Tambahan di sini ===
        output_name = input("Masukkan nama file output (tanpa ekstensi): ")
        output = f"{output_name}.png"

        encode_message(cover, message, output)

    elif choice == '2':
        stego = input("Masukkan path gambar hasil stego: ")
        decode_message(stego)

    else:
        print("❌ Pilihan tidak valid.")
