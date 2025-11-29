from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
import sys

# Check command line arguments
if len(sys.argv) < 2:
    print("Usage: python long-jpg-2-pdf.py <input_image> [output_pdf]")
    print("Example: python long-jpg-2-pdf.py image.jpg output.pdf")
    sys.exit(1)

# Get input and output paths from command line
input_path = sys.argv[1]

# If output path not provided, use input filename with .pdf extension
if len(sys.argv) >= 3:
    output_path = sys.argv[2]
else:
    output_path = os.path.splitext(input_path)[0] + ".pdf"

# Open the image
img = Image.open(input_path)
img_width, img_height = img.size

print(f"Original image size: {img_width} x {img_height} pixels")

# PDF page dimensions (letter size in points: 612 x 792)
page_width, page_height = letter
margin = 36  # 0.5 inch margins

# Available width for the image (page width minus margins)
available_width = page_width - (2 * margin)

# Scale factor to fit image width to page width
scale = available_width / img_width

# Scaled image dimensions
scaled_width = img_width * scale
scaled_height = img_height * scale

print(f"Scale factor: {scale:.4f}")
print(f"Scaled image size: {scaled_width:.0f} x {scaled_height:.0f} points")

# Available height per page (page height minus margins)
available_height = page_height - (2 * margin)

# Calculate number of pages needed
num_pages = int(scaled_height / available_height) + 1
print(f"Number of pages needed: {num_pages}")

# Create PDF
c = canvas.Canvas(output_path, pagesize=letter)

# For each page, we need to draw a portion of the image
for page_num in range(num_pages):
    # Calculate which portion of the original image to use for this page
    # Working in original image pixel coordinates
    
    # The portion of scaled height this page covers
    y_start_scaled = page_num * available_height
    y_end_scaled = min((page_num + 1) * available_height, scaled_height)
    
    # Convert back to original image coordinates
    y_start_original = int(y_start_scaled / scale)
    y_end_original = int(y_end_scaled / scale)
    
    # Crop the image for this page
    # PIL crop uses (left, upper, right, lower)
    cropped = img.crop((0, y_start_original, img_width, y_end_original))
    
    # Save temporary cropped image
    temp_path = f"temp_page_{page_num}.png"
    cropped.save(temp_path, "PNG")
    
    # Calculate dimensions for this cropped piece
    cropped_scaled_height = (y_end_original - y_start_original) * scale
    
    # Draw on PDF - y coordinate is from bottom in reportlab
    # We want the image at the top of the page
    y_position = page_height - margin - cropped_scaled_height
    
    c.drawImage(temp_path, margin, y_position, 
                width=scaled_width, height=cropped_scaled_height)
    
    # Clean up temp file
    os.remove(temp_path)
    
    print(f"Page {page_num + 1}: rows {y_start_original}-{y_end_original} of original image")
    
    # Add new page if not the last page
    if page_num < num_pages - 1:
        c.showPage()

c.save()
print(f"\nPDF saved to: {output_path}")