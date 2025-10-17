import os
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

INPUT_DIR = "input_images"
OUTPUT_PDF = "output.pdf"
PAGE_SIZE = A4  # width, height in points (1 pt = 1/72 inch) 

def preprocess_image(image_path: str):
    """This function should do all preprocessing of the images 

    Args:
        image_path (str): The Input path of the image
        

    Returns:
        _type_: The preprocessed image
    """
    # Remove transparent background and crop to visible area or any other preprocessing steps

    image = Image.open(image_path)
    if image.mode == 'RGBA':
        background = Image.new("RGB", image.size, (255, 255, 255))
        background.paste(image, mask=image.split()[3])  # 3 is the alpha channel
        image = background
    else:
        image = image.convert("RGB")
    
    bbox = image.getbbox()
    if bbox:
        image = image.crop(bbox)
    return image


def generate_pdf(input_dir: str, output_pdf_path : str, page_size):
    """This is the main function to generate the PDF

    Args:
        input_dir (str): The input directory containing the images
        output_pdf_path (str): The path to save the generated PDF
        page_size (_type_): The page size of the PDF (A4, Letter, etc.)
    """

    # Write the logic to pack the images into the PDF here

    c = canvas.Canvas(output_pdf_path, pagesize=page_size)
    page_width, page_height = page_size
    # Get all image files
    image_files = [f for f in os.listdir(input_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    for filename in image_files:
        image_path = os.path.join(input_dir, filename)
        
        img = preprocess_image(image_path)
        temp_path = os.path.join(input_dir, "temp.jpg")
        img.save(temp_path)
        
        # Get image size
        img_width, img_height = img.size
        
        # Scale image to fit the page (keep aspect ratio)
        scale = min(page_width / img_width, page_height / img_height)
        new_width = img_width * scale
        new_height = img_height * scale
        
        # Center the image on the page
        x = (page_width - new_width) / 2
        y = (page_height - new_height) / 2
        
        # Draw image on the PDF
        c.drawImage(temp_path, x, y, new_width, new_height)
        c.showPage()

     
    c.save()


def compress_images(input_image_path: str, output_image_path: str, compression_level: int=5):
    """This function should compress the images to make the PDF size as minimun 

    Args:
        input_image_path (str): The path of the input image
        output_image_path (str): The path to save the compressed image
        compression_level (int) default 5: The compression level Ex: 0-9 where 0 is no compression and 9 is maximum compression

    Returns:
        _type_: The path of the compressed image
    """
    # Write the logic to compress the images here
     # Open the image
    image = Image.open(input_image_path)
    
    # Convert image to RGB (if not already)
    if image.mode != "RGB":
        image = image.convert("RGB")
    
    # Determine JPEG quality from compression_level
    # 0 → 100 (best quality, largest file), 9 → 10 (lowest quality, smallest file)
    quality = max(10, 100 - compression_level * 10)
    
    # Save compressed image as JPEG
    image.save(output_image_path, "JPEG", quality=quality, optimize=True)
    

    return output_image_path


if __name__ == "__main__":
    
    generate_pdf(INPUT_DIR, OUTPUT_PDF, PAGE_SIZE)