Text Cleaning & Preprocessing


Learning Goal
    Clean extracted medical report text
    Remoe headers, footers, page numbers
    Normalize text for NLP processing
    Split reports into meaningful sentences
    Build a reusable preprocessing pipeline
    Prepare data for NER, Embeddings, and RAG

Why Is Text Cleaning Important?

    Apollo Hospital
    Patient ID: 12345
    Page 1 of 3

    FINDINGS:
    Patchy opacity in right lower lobe.

    Page 2 of 3
    Confidential Medical Report

    IMPRESSION:
    Possible pneumonia.


If we directly send this to an LLM:

    Patient ID becomes noise
    Page numbers become noise
    Hospital names become noise

    Garbage Input → Garbage Output

AI Pipeline So Far
    PDF
    ↓
    Text Extraction
    ↓
    Text Cleaning
    ↓
    Sentence Segmentation
    ↓
    NER
    ↓
    Embeddings
    ↓
    RAG

Today we build the highlighted part.

Sample Raw Medical Report
    Create: data/raw_report.txt
        Apollo Hospital

        Patient ID: 12345

        Page 1 of 2

        EXAM:
        Chest X-ray

        FINDINGS:
        Patchy opacity in right lower lobe.
        Mild cardiomegaly.

        Page 2 of 2

        Confidential Medical Report

        IMPRESSION:
        Possible pneumonia.

        CONCLUSION:
        Clinical follow-up advised.


    Step 1: Read File
        Create: backend/preprocessing.py
            def read_report(file_path):
                with open(file_path, "r", encoding="utf-8") as file:
                    return file.read()


            if __name__ == "__main__":
                text = read_report("../data/raw_report.txt")
                print(text)



Step 2: Remove Page Numbers
    Problem
    Medical reports often contain:
        Page 1 of 5
        Page 2 of 5
        Page 3 of 5

    These add noise.
        import re
        def remove_page_numbers(text):
            return re.sub(r'Page \d+ of \d+', '', text)


def remove_headers_footers(text):

    headers = [
        "Apollo Hospital",
        "Confidential Medical Report"
    ]

    for item in headers:
        text = text.replace(item, "")

    return text


def remove_patient_info(text):

    text = re.sub(r'Patient ID:\s*\d+', '', text)

    return text


Step 5: Normalize Text
    Why?
    Medical reports may contain:

    FINDINGS:
        Patchy    opacity

        in right lower lobe.

    Too many spaces and line breaks.

    def normalize_text(text):
        text = re.sub(r'\n+', '\n', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()



    Step 6: Convert to Lowercase

Useful for keyword matching.

def to_lowercase(text):
    return text.lower()






import re
from nltk.tokenize import sent_tokenize


def clean_medical_text(text):

    text = re.sub(r'Page \d+ of \d+', '', text)

    text = re.sub(r'Patient ID:\s*\d+', '', text)

    text = text.replace("Apollo Hospital", "")

    text = text.replace("Confidential Medical Report", "")

    text = re.sub(r'\n+', '\n', text)

    text = re.sub(r'\s+', ' ', text)

    text = text.strip()

    return text


def segment_sentences(text):
    return sent_tokenize(text)





from preprocessing import *
text = read_report("../data/raw_report.txt")

clean_text = clean_medical_text(text)
sentences = segment_sentences(clean_text)

print("\nCLEAN TEXT\n")
print(clean_text)

print("\nSENTENCES\n")

for sentence in sentences:
    print(sentence)


