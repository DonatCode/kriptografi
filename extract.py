from PIL import Image
import numpy as np

def decode_message(encoded_image_path):
    img = Image.open(encoded_image_path)
    img_np = np.array(img)

    bits = ""

    for i in range(img_np.shape[0]):
        for j in range(img_np.shape[1]):
            for k in range(3):
                bits += str(img_np[i][j][k] & 1)

                if bits.endswith("1111111111111110"):
                    bits = bits[:-16]
                    message = ""
                    for b in range(0, len(bits), 8):
                        byte = bits[b:b+8]
                        message += chr(int(byte, 2))
                    return message
    return "[Gagal] Tidak ditemukan pesan."

# MAIN
gambar = input("Masukkan gambar stego (misal: hasil_stego.png): ")
pesan = decode_message(gambar)
print("\nPesan di dalam gambar:", pesan)