import os
from PIL import Image
import pillow_heif

# Register HEIC support
pillow_heif.register_heif_opener()

input_folder = os.path.expanduser("~/Desktop/fijn")
output_pdf = os.path.expanduser("~/Desktop/fijn/output.pdf")

extensions = (".jpg", ".jpeg", ".heic")

files = [
    os.path.join(input_folder, f)
    for f in os.listdir(input_folder)
    if f.lower().endswith(extensions)
]
files.sort(key=lambda x: x.lower())

images = []
for file in files:
    img = Image.open(file).convert("RGB")
    images.append(img)

first = images.pop(0)
first.save(output_pdf, save_all=True, append_images=images)

print("Done:", output_pdf)
