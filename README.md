# Long JPG to PDF Converter

A Python script that converts tall/long JPG images into multi-page PDFs with proper scaling and page breaks.

## Features

- Automatically splits long images across multiple PDF pages
- Scales images to fit letter-size pages (8.5" x 11")
- Maintains aspect ratio
- Adds 0.5" margins on all sides
- Handles images of any height

## Requirements

- Python 3.x
- Pillow (PIL)
- ReportLab

## Installation

1. Clone this repository
2. Install dependencies:

```bash
pip install Pillow reportlab
```

Or using a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install Pillow reportlab
```

## Usage

```bash
python long-jpg-2-pdf.py <input_image> [output_pdf]
```

### Examples

Convert an image (output will be `image.pdf`):
```bash
python long-jpg-2-pdf.py image.jpg
```

Convert an image with custom output name:
```bash
python long-jpg-2-pdf.py screenshot.jpg my-document.pdf
```

## How It Works

1. Opens the input image and calculates its dimensions
2. Determines the scale factor to fit the image width to the page width (minus margins)
3. Calculates how many pages are needed based on the scaled image height
4. Crops the original image into sections for each page
5. Draws each section on a PDF page with proper scaling
6. Saves the final multi-page PDF

## License

MIT
