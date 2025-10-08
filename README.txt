ColorLetterSegmentation-HSV
Automated pipeline for segmenting colored letters using OpenCV and HSV. Applies Gaussian filtering, HSV masking, morphological cleaning, and contour cropping to extract letters. Robust to background and color variations. Ideal for vision tasks and educational use.

📦 Features
✅ Gaussian filtering for noise reduction

✅ HSV color space conversion for stable segmentation

✅ Binary masking per color range

✅ Morphological cleaning with elliptical kernel

✅ Contour-based cropping and extraction

✅ Visual output using Matplotlib

🛠️ Installation
bash
pip install opencv-python numpy matplotlib
▶️ Usage
Place your image (e.g. im1.png) in the project folder, then run:

bash
python Traitemen3.py im1.png
The script will:

Process the image

Generate masks for each defined color

Extract and crop each letter

Save results as segmente_im1_lettre_COLOR.png

📁 Folder Structure
Code
ColorLetterSegmentation-HSV/
│
├── Traitemen3.py
├── im1.png
├── segmente_im1_lettre_VERT.png
├── segmente_im1_lettre_BLEU.png
├── segmente_im1_lettre_ORANGE.png
└── ...
🧪 Examples
Processed images include:

im1.png – Letters A (orange), B (green), C (blue) on black background

im2.png – Letters with textured background

im3.png – Letters on white background with overlapping colors

📚 References
OpenCV Documentation

Gonzalez & Woods – Digital Image Processing

Bradski & Kaehler – Learning OpenCV

Matplotlib Docs

📌 License
This project is open-source and free to use for educational and research purposes.
