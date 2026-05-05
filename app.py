from fastapi import FastAPI, UploadFile, File
import fitz  # PyMuPDF
import io

app = FastAPI()

def extract_text(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages = []

    for i in range(len(doc)):
        text = doc[i].get_text()

        # OCR fallback trigger
        if not text.strip():
            continue

        pages.append({
            "page": i + 1,
            "text": text
        })

    return pages


def chunk_text(text, size=800, overlap=100):
    chunks = []
    for i in range(0, len(text), size - overlap):
        chunks.append(text[i:i+size])
    return chunks


@app.post("/process-pdf")
async def process_pdf(file: UploadFile = File(...)):
    try:
        pdf_bytes = await file.read()

        pages = extract_text(pdf_bytes)

        all_chunks = []

        for p in pages:
            chunks = chunk_text(p["text"])

            for c in chunks:
                all_chunks.append({
                    "text": c,
                    "page": p["page"]
                })

        return {
            "status": "success",
            "text_chunks": all_chunks
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
