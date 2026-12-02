from pypdf import PdfReader
from PIL import Image
import pytesseract
from pathlib import Path

path=Path("")
output_folder=Path("output/Images")
output_folder.mkdir(parents=True,exist_ok=True)

reader=PdfReader(path)
print(f"Number of pages in the PDF: {len(reader.pagesa)}")


print(f"Extracting image from path{path}")

with open(path,"w",encoding="utf-8")as file:
    for page in reader.pages:
        for images in page.images:
            text=pytesseract.image_to_string(images);
            print(text)
            file.write(text)
Print("done")