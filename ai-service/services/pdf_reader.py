from pypdf import PdfReader
import os

UPLOAD_FOLDER = "/Users/shwet/Desktop/ai-study-assistant/backend/uploads"


def extract_text_from_pdf(file_path):

    if not file_path:
        raise ValueError("file_path is empty")

    if not os.path.isabs(file_path):
        file_path = os.path.join(UPLOAD_FOLDER, file_path)

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text