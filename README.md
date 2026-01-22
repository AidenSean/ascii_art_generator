# ASCII Art Generator

A simple Python tool to convert images into ASCII art.

## Requirements
- Python 3.x
- Pillow

## Installation
1. Clone the repository.
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Usage
Run the script with an image path:
```sh
python main.py path/to/image.jpg
```

Optional arguments:
- `--width`: Set the width of the output (default: 100).
- `--output`: Save the output to a text file.

Example:
```sh
python main.py my_photo.jpg --width 150 --output art.txt
```

## License
MIT
