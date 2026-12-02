from pypdf import PdfReader
from PIL import Image

reader=PdfReader("/Users/jagjeetkumar/Downloads/resume_jagjeet.pdf")
print(len(reader.pages))
for page in reader.pages:
    text=page.extract_text()
    print(text)
    