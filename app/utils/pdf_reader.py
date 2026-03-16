from pypdf import PdfReader
import requests
import os
import uuid

TEMP_FOLDER="data"

def read_pdf(file_path):

    if file_path.startswith("http"):

        response = requests.get(file_path)

        filename = f"{uuid.uuid4()}.pdf"

        local_path = os.path.join(TEMP_FOLDER, filename)

        with open(local_path, "wb") as f:
            f.write(response.content)

        file_path = local_path
    
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text
