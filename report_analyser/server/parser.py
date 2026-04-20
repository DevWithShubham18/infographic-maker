import fitz
from langchain_text_splitters import RecursiveCharacterTextSplitter


def process_pdf(file_bytes: bytes) -> list[str]:
    print("opening pdf")

    doc = fitz.open(stream=file_bytes, filetype="pdf")

    text = ""
    for p in doc:
        text += p.get_text()
        text += "\n"

    print("text length:", len(text))

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    print("splitting...")

    chunks = splitter.split_text(text)

    print("chunks:", len(chunks))

    return chunks