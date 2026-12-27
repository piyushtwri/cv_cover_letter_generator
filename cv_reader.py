from pathlib import Path
from docx import Document
from pypdf import PdfReader



def read_cv(file, file_name):
    extention= Path(file_name).suffix.lower()
    if extention==".pdf":
        text= "\n".join(page.extract_text() for page in PdfReader(file).pages)
    elif extention==".docx":
        text = "\n".join(paragraph.text for paragraph in Document(file).paragraphs)
    elif extention==".txt":
        text =file.read().decode('utf-8')
    else:
        raise ValueError(f"the file {file_name} should be pdf/word/text")
    if not text.strip():
        raise ValueError(f"could not read the file {file_name}")
    return text
