from PIL import Image
import io

END_MARKER = "1111111111111110"

def hide(image_file, message):
    img = Image.open(image_file).convert("RGB")
    pixels = img.load()

    binary = ''.join(format(ord(c), '08b') for c in message) + END_MARKER
    data_index = 0
    msg_length = len(binary)

    for y in range(img.height):
        for x in range(img.width):
            if data_index >= msg_length:
                break

            r, g, b = pixels[x, y]
            r_bin = format(r, '08b')
            g_bin = format(g, '08b')
            b_bin = format(b, '08b')

            if data_index < msg_length:
                r_bin = r_bin[:-1] + binary[data_index]
                data_index += 1
            if data_index < msg_length:
                g_bin = g_bin[:-1] + binary[data_index]
                data_index += 1
            if data_index < msg_length:
                b_bin = b_bin[:-1] + binary[data_index]
                data_index += 1

            pixels[x, y] = (int(r_bin, 2), int(g_bin, 2), int(b_bin, 2))

        if data_index >= msg_length:
            break

    output_buffer = io.BytesIO()
    img.save(output_buffer, format="PNG")
    output_buffer.seek(0)
    return output_buffer


def reveal(image_file):
    img = Image.open(image_file).convert("RGB")
    pixels = img.load()

    binary_data = ""

    for y in range(img.height):
        for x in range(img.width):
            r, g, b = pixels[x, y]

            binary_data += format(r, '08b')[-1]
            binary_data += format(g, '08b')[-1]
            binary_data += format(b, '08b')[-1]

            if END_MARKER in binary_data:
                binary_data = binary_data.replace(END_MARKER, "")
                break
        else:
            continue
        break

    text = ""
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i + 8]
        if len(byte) == 8:
            text += chr(int(byte, 2))

    return text
