from pathlib import Path
import docx
from PyPDF2 import PdfReader

def extract_text_from_pdf(file_path: Path) -> str:
    """Extracts text content from a PDF file."""
    print(f"[PARSER LOG] Attempting to extract text from PDF: {file_path.name}")
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        if text:
            print(f"[PARSER LOG] SUCCESS: Extracted {len(text)} characters from PDF.")
        else:
            print(f"[PARSER LOG] WARNING: No text found in PDF: {file_path.name}. The file might be an image-based PDF.")
        return text
    except Exception as e:
        print(f"[PARSER LOG] ERROR: Could not read PDF file {file_path.name}. Reason: {e}")
        return ""

def extract_text_from_docx(file_path: Path) -> str:
    """Extracts text content from a DOCX file."""
    print(f"[PARSER LOG] Attempting to extract text from DOCX: {file_path.name}")
    try:
        doc = docx.Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs if para.text])
        
        if text:
            print(f"[PARSER LOG] SUCCESS: Extracted {len(text)} characters from DOCX.")
        else:
            print(f"[PARSER LOG] WARNING: No text found in DOCX: {file_path.name}.")
        return text
    except Exception as e:
        print(f"[PARSER LOG] ERROR: Could not read DOCX file {file_path.name}. Reason: {e}")
        return ""

def parse_resume(file_path: Path) -> str:
    """
    Parses a resume file (PDF or DOCX) and returns its text content.
    """
    print(f"\n--- [PARSER LOG] Starting parsing for {file_path.name} ---")
    if not file_path.exists():
        print(f"[PARSER LOG] FATAL: File does not exist at path: {file_path}")
        return "ERROR: File not found on server."

    extension = file_path.suffix.lower()
    if extension == ".pdf":
        return extract_text_from_pdf(file_path)
    elif extension == ".docx":
        return extract_text_from_docx(file_path)
    else:
        print(f"[PARSER LOG] Unsupported file type: {extension} for file {file_path.name}")
        return f"Unsupported file type: {extension}"