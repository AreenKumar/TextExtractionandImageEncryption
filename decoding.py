from PIL import Image

def decode_message_from_image(image_path):
    try:
        # Open the image
        img = Image.open(image_path)
        img = img.convert('RGB')  # Ensure RGB mode
        pixels = list(img.getdata())
        width, height = img.size

        binary_message = ""
        delimiter = "1111111111111110"
        
        # Iterate through all pixels in order
        for pixel in pixels:
            r, g, b = pixel
            # Extract LSB from each color channel
            binary_message += str(r & 1)
            binary_message += str(g & 1)
            binary_message += str(b & 1)
            
            # Check for delimiter after each pixel
            if delimiter in binary_message:
                binary_message = binary_message[:binary_message.index(delimiter)]
                break

        # Debug: Print binary message
        print(f"Binary Message: {binary_message}")

        # Ensure the binary message length is a multiple of 8
        if len(binary_message) % 8 != 0:
            raise ValueError("Invalid binary message length; not divisible by 8.")

        # Convert binary to text
        decoded_chars = []
        for i in range(0, len(binary_message), 8):
            byte = binary_message[i:i+8]
            decoded_chars.append(chr(int(byte, 2)))

        # Debug: Print decoded characters
        print(f"Decoded Characters: {decoded_chars}")

        # Filter non-printable ASCII characters
        message = ''.join(char for char in decoded_chars if 32 <= ord(char) <= 126)

        if not message:
            raise ValueError("Decoded message contains invalid or non-printable characters.")

        return message
    except Exception as e:
        raise Exception(f"Decoding failed: {e}")


