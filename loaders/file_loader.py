import docx2txt
import pandas as pd
from pptx import Presentation

from engines.ocr_engine import image_to_text


def load_file(file_path, extension):

    text = ""

    if extension == "pdf":

        from langchain_community.document_loaders import PyPDFLoader

        loader = PyPDFLoader(file_path)

        pages = loader.load()

        for p in pages:
            text += p.page_content


    elif extension == "docx":

        text += docx2txt.process(file_path)


    elif extension == "txt":

        with open(file_path, "r", encoding="utf-8") as f:
            text += f.read()


    elif extension == "csv":

        df = pd.read_csv(file_path)

        text += df.to_string()


    elif extension == "pptx":

        prs = Presentation(file_path)

        for slide in prs.slides:

            for shape in slide.shapes:

                if hasattr(shape, "text"):
                    text += shape.text


    elif extension in ["png", "jpg", "jpeg"]:

        text += image_to_text(file_path)


    return text