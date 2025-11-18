import tempfile

from pdf2image import convert_from_path

from src.core.config import settings
from src.core.llm.openai_model import openai_model


def score(*, prompt: str):
    return openai_model.generate(input=prompt)


def ocr_pdf(*, pdf_path: str):
    with tempfile.TemporaryDirectory() as tmp_folder:
        import os

        # name_without_ext = os.path.splitext(os.path.basename(pdf_path))[0]

        convert_from_path(
            pdf_path, output_folder=tmp_folder, fmt="png", output_file="parsed_image_"
        )

        pdf_string = ""

        filenames = sorted(os.listdir(tmp_folder))

        # open and loop all paths in local_path
        for index, filename in enumerate(filenames):
            pdf_string += (
                f"\n\n\n =============== page {index + 1} ============== \n\n\n"
            )
            file_path = os.path.join(tmp_folder, filename)
            from markitdown import MarkItDown
            from openai import OpenAI

            client = OpenAI(api_key=settings.OPENAI_API_KEY)
            md = MarkItDown(
                llm_client=client,
                llm_model="gpt-4.1",
                llm_prompt="Extract content in image and return markdown format",
            )
            result = md.convert(file_path)
            print(result.text_content)

            pdf_string += result.text_content

        # with open(
        #     f"output/markitdown/{name_without_ext}.txt", "w", encoding="utf-8"
        # ) as f:
        #     f.write(pdf_string)

        return pdf_string
