🖼️ Image to PDF Converter (Task 1 – Learn Basics)
📘 Overview

This project is a simple Python program that takes a bunch of images with different sizes and shapes and converts them into a neatly arranged PDF file — while keeping the aspect ratio of each image.

The main goal is to:

Preprocess images (remove transparent background, crop visible area)

Fit them into pages of a PDF (A4 size)

Compress them to reduce overall file size

This task helped me understand:

How to work with images using Pillow (PIL)

How to generate PDF files using ReportLab

How to organize code into functions and make it clean and readable

🧠 What the Program Does

Takes input images from a folder named input_images/

Removes transparent backgrounds (if any)

Crops images to the visible area

Keeps the aspect ratio of images intact

Scales and centers each image onto an A4 page

Combines all images into a single output.pdf file

Optionally compresses images to reduce size

🛠️ Requirements

You’ll need Python 3.8+ and the following libraries:

Pillow
reportlab


(They are listed in the requirements.txt file.)

To install everything, simply run:

pip install -r requirements.txt

🚀 How to Run the Program

Follow these simple steps to test and run the project:

Clone the repository

git clone https://github.com/raviprakash-kalivemula/learnbasics_task1.git


(Replace with your actual repo link.)

Navigate into the folder

cd learnbasics_task1



Install dependencies

pip install -r requirements.txt


Add your images

Put all the images you want to convert inside the input_images/ folder.

Run the script

python task_1_starter_code.py


Check the output

After running, you’ll see output.pdf created in the project folder.

🧩 How the Code Works
1️⃣ preprocess_image()

Opens the image.

Removes transparent background if present.

Crops the image to the visible area.

Converts to RGB to ensure compatibility.

2️⃣ generate_pdf()

Reads all images from input_images/.

Scales and centers each image to fit on an A4 page.

Draws each image on a new page of the PDF.

Saves the final PDF as output.pdf.

3️⃣ compress_images()

Reduces the file size of images before packing.

Uses a compression level (0–9) where 9 gives the smallest file.

🧪 Example Folder Structure
learnbasics_task1/
│
├── input_images/
│   ├── image1.png
│   ├── image2.jpg
│   └── ...
│
├── task_1_starter_code.py
├── sample_data_generation.py
├── requirements.txt
└── README.md

