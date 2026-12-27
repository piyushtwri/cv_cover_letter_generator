from pathlib import Path
from docx import Document
from pypdf import PdfReader



def read_cv(path):
    extention= Path(path).suffix.lower()
    if extention==".pdf":
        text= "\n".join(page.extract_text() for page in PdfReader(path).pages)
    elif extention==".docx":
        text = "\n".join(paragraph.text for paragraph in Document(path).paragraphs)
    elif extention==".txt":
        text = Path(path).read_text(encoding="utf-8")
    else:
        raise ValueError(f"the file {path} should be pdf/word/text")
    if not text.strip():
        raise ValueError(f"could not read the file {path}")
    return text

if __name__ == "__main__":
    print(read_cv("cv.pdf")[:1000])