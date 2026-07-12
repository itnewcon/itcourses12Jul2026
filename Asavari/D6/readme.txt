Named Entity Recognition

Learning Goal:
    Understand what NER is 
    Learn why generic NLP models are insufficient for healthcare
    Use spaCy for general NLP tasks
    Use SciSpaCy for medical entry extraction
    Extract diseases, symptoms, organs, medications, anatomical structures and procedures.
    Convert extracted entities into structured JSON
    Build a reusable medical NER module for the project

What is NER ?
    that identifies important words or phrases (entities) in text and classifies 
    them into predefined categories

    For a medical report, NER identifies information such as:

    Pneumonia   Disease
    Fever       Symptom


Why is NER Important?

    Consider this medical report:

    FINDINGS:
        Patchy opacity in the right lower lobe.
        Mild cardiomegaly.

        IMPRESSION:
        Possible pneumonia.

        Medication:
        Amoxicillin.

    A human instantly understands:

        Disease → Pneumonia
        Organ → Right lower lobe
        Medication → Amoxicillin

    A computer initially sees only plain text.
        NER transforms it into structured information.




Our AI Pipeline
    Medical PDF
        ↓
    Text Extraction
        ↓
    Cleaning
        ↓
    Named Entity Recognition
        ↓
    Structured Medical Data
        ↓
    Embeddings
        ↓
    Vector Database
        ↓
    RAG
        ↓
    LLM


spaCy vs SciSpaCy
    medical vocabulary : limited     excellent


What is SciSpaCy ?
    extension of SpaCy trained specifically on biomedical and clinical text.

Step 1 : Install spaCy
    pip install spacy

Step 2 : python -m spacy download en_core_web_sm

Step 3: Install SciSpaCy
    pip install scispacy

Project Structure
    medical-ai-assistant/

    backend/
        medical_ner.py

    data/
        sample_report.txt

    main.py




Sample Medical Report

Create:

data/sample_report.txt
EXAM:
Chest X-ray

FINDINGS:
Patchy opacity in the right lower lobe.
Mild cardiomegaly.
No pleural effusion.

IMPRESSION:
Possible pneumonia.

Medication:
Amoxicillin.
Reading the Report
def read_report(path):

    with open(path, "r", encoding="utf-8") as file:
        return file.read()


report = read_report("data/sample_report.txt")

print(report)
Using spaCy
import spacy

nlp = spacy.load("en_core_web_sm")

text = "Patient has pneumonia in the right lung."

doc = nlp(text)

for token in doc:
    print(token.text)

Output:

Patient
has
pneumonia
in
the
right
lung
.
Using SciSpaCy
import spacy

nlp = spacy.load("en_core_sci_sm")

text = """
Patient has pneumonia.
Patchy opacity seen in the right lower lobe.
"""

doc = nlp(text)

for entity in doc.ents:
    print(entity.text)

Expected output (varies by model):

pneumonia
Patchy opacity
right lower lobe



Extracting Entities into JSON
import spacy
import json

nlp = spacy.load("en_core_sci_sm")

text = """
Patient has pneumonia.
Patchy opacity in right lower lobe.
"""

doc = nlp(text)

entities = []

for ent in doc.ents:

    entities.append({
        "entity": ent.text,
        "label": ent.label_
    })

print(json.dumps(entities, indent=4))

Example output:

[
    {
        "entity": "pneumonia",
        "label": "DISEASE"
    },
    {
        "entity": "right lower lobe",
        "label": "ANATOMY"
    }
]

Note: The exact labels depend on the model you use. Some SciSpaCy models focus on identifying spans, while others require additional linking components for standardized medical concepts.







Building a Medical NER Function
import spacy

nlp = spacy.load("en_core_sci_sm")


def extract_entities(text):

    doc = nlp(text)

    entities = []

    for entity in doc.ents:

        entities.append({
            "text": entity.text,
            "label": entity.label_
        })

    return entities
Testing
report = """
Chest X-ray

Patchy opacity in right lower lobe.

Possible pneumonia.

Medication:
Amoxicillin.
"""

results = extract_entities(report)

for item in results:

    print(item)
Output
{'text': 'Chest X-ray', 'label': 'PROCEDURE'}

{'text': 'right lower lobe', 'label': 'ANATOMY'}

{'text': 'pneumonia', 'label': 'DISEASE'}

{'text': 'Amoxicillin', 'label': 'MEDICATION'}

(Actual labels depend on the installed model and pipeline.)

pip uninstall spacy scispacy -y
pip install "spacy==3.7.5"
pip install scispacy


python --version
python -m spacy info
pip show spacy
pip show scispacy


python -m spacy download en_core_web_sm
python -m spacy validate

pip show scispacy

Converting to Structured JSON
def group_entities(entity_list):

    grouped = {}

    for entity in entity_list:

        label = entity["label"]

        grouped.setdefault(label, []).append(entity["text"])

    return grouped

Example:

{
    "DISEASE": [
        "pneumonia"
    ],
    "ANATOMY": [
        "right lower lobe"
    ],
    "MEDICATION": [
        "Amoxicillin"
    ]
}



Step 1 Remove the virtual environment

From your project folder:

deactivate

Delete the venv:

rm -rf .venv
Step 2 Create a new environment
python3 -m venv .venv

Activate:

source .venv/bin/activate

Upgrade pip:

python -m pip install --upgrade pip
Step 3 Install ONLY spaCy
pip install spacy

Check:

python -m spacy info

You should see something similar to:

spaCy 3.8.x
Pipelines: None
Step 4 Install the English model
python -m spacy download en_core_web_sm

Verify:

import spacy

nlp = spacy.load("en_core_web_sm")

print("Success")
Step 5 Install SciSpaCy
pip install scispacy

Check:

pip show scispacy
Step 6 Install the SciSpaCy Model

This is the step almost every tutorial gets wrong.

You DO NOT use

python -m spacy download en_core_sci_sm