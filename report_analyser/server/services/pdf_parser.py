import fitz
import structlog
from langchain_text_splitters import RecursiveCharacterTextSplitter

log = structlog.get_logger(__name__)


def process_pdf(file_bytes: bytes) -> list[str]:
    log.info("Parsing PDF")

    doc = fitz.open(stream=file_bytes, filetype="pdf")

    text = ""
    parts = [p.get_text() for p in doc]
    text = "\n".join(parts)  # type:ignore

    log.info("Text extracted", total_chars=len(text))

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=200, length_function=len
    )

    log.info("Splitting the documents")
    chunks = splitter.split_text(text)

    log.info("Chunks extracted", chunks=len(chunks))

    return chunks
