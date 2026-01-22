import argparse
import sys
from PIL import Image

ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width / 1.65  # Adjust for character aspect ratio
    new_height = int(new_width * ratio)
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    characters = "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    return characters

def main(new_width=100):
    parser = argparse.ArgumentParser(description="Convert an image to ASCII art.")
    parser.add_argument("image_path", help="Path to the image file.")
    parser.add_argument("--width", type=int, default=100, help="Output width in characters.")
    parser.add_argument("--output", help="Save output to a text file.")
    
    args = parser.parse_args()

    try:
        image = Image.open(args.image_path)
    except Exception as e:
        print(e)
        return

    new_image_data = pixels_to_ascii(grayify(resize_image(image, args.width)))
    
    pixel_count = len(new_image_data)
    ascii_image = "\n".join(new_image_data[i:(i+args.width)] for i in range(0, pixel_count, args.width))
    
    print(ascii_image)
    
    if args.output:
        with open(args.output, "w") as f:
            f.write(ascii_image)
        print(f"\nSaved to {args.output}")

if __name__ == "__main__":
    main()
