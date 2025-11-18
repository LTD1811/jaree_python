import tempfile

import fastapi
import pytesseract
import uvicorn
from pdf2image import convert_from_path
from PIL import Image
from starlette.middleware.cors import CORSMiddleware

from src.core.config import settings
from src.routers import router_root

app = fastapi.FastAPI()

app.include_router(router_root)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=settings.CORS_ORIGINS_REGEX,
    allow_credentials=True,
    allow_methods=("GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"),
    allow_headers=settings.CORS_HEADERS,
)


@app.get("/healthcheck")
async def health_check():
    return {"status": "ok"}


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
            pdf_string += (
                f"\n\n\n =============== page {index + 1} ============== \n\n\n"
            )
            file_path = os.path.join(tmp_folder, filename)
            page_string = pytesseract.image_to_string(Image.open(file_path))

            pdf_string += page_string

        with open(f"output/{name_without_ext}.txt", "w", encoding="utf-8") as f:
            f.write(pdf_string)

        return pdf_string


if __name__ == "__main__":
    import os

    folder_path = "data/pitch"
    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]

    for pdf in pdf_files:
        pdf_path = os.path.join(folder_path, pdf)

        ocr_pdf(pdf_path=pdf_path)

    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
