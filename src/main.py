import fastapi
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


if __name__ == "__main__":
    # import os

    # folder_path = "data/pitch"
    # pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]

    # for pdf in pdf_files:
    #     pdf_path = os.path.join(folder_path, pdf)

    #     ocr_pdf(pdf_path=pdf_path)
    import uvicorn

    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
