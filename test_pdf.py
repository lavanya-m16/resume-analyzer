from PyPDF2 import PdfReader

reader = PdfReader("Lavanya_snowflakedeveloper.pdf")

for page in reader.pages:
    print(page.extract_text())