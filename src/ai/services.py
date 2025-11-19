import tempfile
from pathlib import Path

from loguru import logger
from markitdown import MarkItDown
from openai import OpenAI
from pdf2image import convert_from_path

from src.core.config import settings
from src.core.llm.openai_model import openai_model


def score(*, prompt: str):
    return openai_model.generate(input=prompt)


def ocr_pdf(*, pdf_path: str):
    with tempfile.TemporaryDirectory() as tmp_folder:
        convert_from_path(
            pdf_path, output_folder=tmp_folder, fmt="png", output_file="parsed_image_"
        )

        pdf_string = ""

        tmp_path = Path(tmp_folder)
        filenames = sorted([f.name for f in tmp_path.iterdir()])

        # open and loop all paths in local_path
        for index, filename in enumerate(filenames):
            pdf_string += f"\n\n\n =============== page {index + 1} ============== \n\n\n"
            file_path = tmp_path / filename

            client = OpenAI(api_key=settings.OPENAI_API_KEY)
            md = MarkItDown(
                llm_client=client,
                llm_model="gpt-4.1",
                llm_prompt="Extract content in image and return markdown format",
            )
            result = md.convert(str(file_path))
            logger.info(f"Converted page {index + 1}: {result.text_content[:100]}...")

            pdf_string += result.text_content

        return pdf_string
