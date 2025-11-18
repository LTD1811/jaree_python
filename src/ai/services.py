import tempfile

import pytesseract
from pdf2image import convert_from_path
from PIL import Image

from src.core.llm.openai_model import openai_model


def score(*, prompt: str):
    return openai_model.generate(input=prompt)


def ocr_pdf(*, pdf_path: str):
    with tempfile.TemporaryDirectory() as tmp_folder:
        import os

        name_without_ext = os.path.splitext(os.path.basename(pdf_path))[0]

        convert_from_path(
            pdf_path, output_folder=tmp_folder, fmt="png", output_file="parsed_image_"
        )

        pdf_string = " "

        filenames = sorted(os.listdir(tmp_folder))

        # open and loop all paths in local_path
        for index, filename in enumerate(filenames):
            pdf_string += f"=============== page {index + 1} ============== \n"
            file_path = os.path.join(tmp_folder, filename)
            page_string = pytesseract.image_to_string(Image.open(file_path))

            pdf_string += page_string

        with open(f"output/{name_without_ext}.txt", "w", encoding="utf-8") as f:
            f.write(pdf_string)

        return pdf_string
