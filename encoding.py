from PIL import Image
import os

def embed_message_in_image(image_path, secret_message):
    print("Starting the embedding process...")
    binary_message = ''.join(format(ord(char), '08b') for char in secret_message)
    binary_message += '1111111111111110'  # EOF marker
    print(f"Binary message to embed: {binary_message}")

    img = Image.open(image_path)
    img = img.convert('RGB')
    pixels = list(img.getdata())
    print(f"Image loaded successfully. Total pixels: {len(pixels)}")

    binary_index = 0
    new_pixels = []

    for pixel in pixels:
        r, g, b = pixel
        if binary_index < len(binary_message):
            r = (r & ~1) | int(binary_message[binary_index])
            binary_index += 1
        if binary_index < len(binary_message):
            g = (g & ~1) | int(binary_message[binary_index])
            binary_index += 1
        if binary_index < len(binary_message):
            b = (b & ~1) | int(binary_message[binary_index])
            binary_index += 1
        new_pixels.append((r, g, b))

    new_pixels.extend(pixels[len(new_pixels):])
    img.putdata(new_pixels)
    output_path = os.path.splitext(image_path)[0] + "_embedded.png"
    img.save(output_path)
    print(f"Message embedded successfully. Saved at: {output_path}")
    return output_path