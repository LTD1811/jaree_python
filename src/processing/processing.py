import csv
import io

from loguru import logger


def process_airtable_csv(
    path: str, columns: list[str] = ["FullName", "PhoneNumber"]
) -> list[str]:
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            text = f.read()
    except FileNotFoundError:
        logger.error(f"File not found: {path}")
        return []
    except UnicodeDecodeError:
        logger.error("File must be UTF-8 encoded")
        return []

    reader = csv.DictReader(io.StringIO(text))

    if reader.fieldnames:
        reader.fieldnames = [h.strip().replace("\ufeff", "") for h in reader.fieldnames]
        logger.info(f"Detected headers: {reader.fieldnames}")
    else:
        logger.error("CSV file is empty or missing header")
        return []

    chunks = []
    for row in reader:
        parts = []
        for col in columns:
            val = row.get(col, "")
            if val:
                val = val.strip()
                if val.lower() != "nan":
                    parts.append(f"{col}: {val}")
        if parts:
            chunks.append(" | ".join(parts))

    if not chunks:
        logger.error("No valid data found in CSV")

    return chunks


def main():
    chunks = process_airtable_csv("data/Enquiries-Grid view.csv")
    for c in chunks:
        print(c)


if __name__ == "__main__":
    main()
