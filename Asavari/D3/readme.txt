PDF and Text Processing Basics

Learning Goal
    Extract text from medical PDF reports
    Handle both simple and complex PDFs
    Understand how AI systems convert documents into usable text
    Build your first PDF -> Raw Text Extract or Pipeline
    
    This is a core foundation step for RAG Systems

Why this Step is important
    Medical  reports are not stored as clean text - they are PDFs

    So your AI pipeline must do:
        PDF Report
            Text Extraction
                Cleaning
                    NER / RAG / LLM

    If extraction is poor -> AI output will be wrong


    Tools you will learn:
        pdfplumber
            best for structured PDFs
            extracts text, tables, layout

        PyMuPDF (fitz)
            Fast and Powerful
            works with scanned and digital pdfs
            industry widely used

    
    Step 1: Install Libraries
        pip install pdfplumber pymupdf

    Step 2: Create Project Structure
        medical-ai-assistant/
        │
        ├── data/
        │   └── sample_report.pdf
        │
        ├── backend/
        │   └── pdf_extractor.py
        │
        └── main.py    
                

    Step 3: Sample Medical PDF
        You can create a simple text-based PDF manually or use this text:

        EXAM: Chest X-ray

        FINDINGS:
        Patchy opacity in right lower lobe.
        Mild cardiomegaly.
        No pleural effusion.

        IMPRESSION:
        Findings suggest pneumonia.

        data/sample_report.pdf

    Step 4: PDF Extraction using pdfplumber
    Create file:
        backend/pdf_extractor.py

    Code:
        import pdfplumber

        def extract_text_pdfplumber(file_path):
            text = ""

            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + "\n"

            return text


        if __name__ == "__main__":
            file_path = "../data/sample_report.pdf"
            text = extract_text_pdfplumber(file_path)

            print("\n--- Extracted Text ---\n")
            print(text)    


    Output:
        EXAM: Chest X-ray

        FINDINGS:
        Patchy opacity in right lower lobe.
        Mild cardiomegaly.
        No pleural effusion.

        IMPRESSION:
        Findings suggest pneumonia.


import fitz  # PyMuPDF

def extract_text_pymupdf(file_path):
    doc = fitz.open(file_path)
    text = ""

    for page in doc:
        text += page.get_text("text") + "\n"

    return text


if __name__ == "__main__":
    file_path = "../data/sample_report.pdf"
    text = extract_text_pymupdf(file_path)

    print("\n--- Extracted Text ---\n")
    print(text)
