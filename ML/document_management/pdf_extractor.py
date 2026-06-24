import fitz


def extract_text(pdf_path):

    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text()

    return text


def clean_text(text):

    text = text.replace("\n", " ")
    text = text.lower()

    return text