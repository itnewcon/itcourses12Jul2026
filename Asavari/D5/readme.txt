Introduction to NLP for Healthcare

Project: Medical Imaging Report Assitant

Learning Goal   
    Understand what NLP is
    Learn how NLP is used in Healthcare
    Understand Named Entity Recognition NER
    Identify medical entities such as diseases, symptoms, organs, medications, and procedures
    Build first medical NER pipeline

What is NLP ?
    Natural Language Processing (NLP) is a branch of Artificial Intelligence (AI) 
    that enables computers to understand, interpret, analyze, 
    and generate human language.

    Patient has mild pneumonia in the right lung

    Disease -> pneumonia
    Severity -> Mild
    Organ -> right lung

    NLP helps convert those words into meaningful information

Why NLP important in Healthcare ?
    Doctors understand or read easily
    computers need NLP to extract useful information

    Medical report:

Findings:
Patchy opacity in the right lower lobe.
Mild cardiomegaly.

    Impression:
    Possible pneumonia.

    A patient may ask:

        "What does this report mean?"

        Our AI pipeline will eventually do this:

            Medical Report
                ↓
            Text Cleaning
                ↓
            NLP
                ↓
            NER   [ nlp technique Identifies important entities in text]
                ↓
            Embeddings
                ↓
            Vector Database
                ↓
            RAG
                ↓
            LLM
                ↓
            Simple Explanation


Entity Type	Example
Disease	    Pneumonia
Symptom	    Chest pain
Organ	    Lung
Medication	Aspirin
Procedure	CT Scan
Anatomy	    Heart
Measurement	2 cm
Lab Value	Hemoglobin            

Sentence:
Patient has pneumonia affecting the right lung.

NER Output:
Word	        Entity
pneumonia	    Disease
right lung	    Organ


Sentence:
Patient complains of chest pain and fever.

NER Output:
Word	        Entity
chest pain	    Symptom
fever	        Symptom


Sample Medical Report
EXAM:
Chest X-ray

FINDINGS:
Patchy opacity in the right lower lobe.
Mild cardiomegaly.

IMPRESSION:
Possible pneumonia.
Manual NER

Let's identify entities manually.

Text	            Entity
Chest X-ray	        Procedure
Patchy opacity	    Finding
Right lower lobe	Anatomy
Cardiomegaly	    Disease/Finding
Pneumonia	        Disease



Rule-Based NER
    Create a simple dictionary-based recognizer.

    Create a file:
        backend/simple_ner.py
            medical_entities = {
                "disease": [
                    "pneumonia",
                    "diabetes",
                    "cancer",
                    "asthma",
                    "hypertension"
                ],

                "symptom": [
                    "fever",
                    "cough",
                    "chest pain",
                    "headache"
                ],

                "organ": [
                    "lung",
                    "heart",
                    "kidney",
                    "liver"
                ]
            }
    Function to Detect Entities
        def find_entities(text):
            text = text.lower()

            results = {}

            for entity_type, words in medical_entities.items():

                results[entity_type] = []

                for word in words:
                    if word in text:
                        results[entity_type].append(word)

            return results
Test Program
    report = """
            Patient has pneumonia.
            The right lung shows opacity.
            Patient complains of fever.
            """
    entities = find_entities(report)
    print(entities)

Output
    {
    'disease': ['pneumonia'],
    'symptom': ['fever'],
    'organ': ['lung']
    }








Real Medical NER with spaCy

    Install spaCy:
        pip install spacy

    Download the English language model:
        python -m spacy download en_core_web_sm
    Example
        import spacy
        nlp = spacy.load("en_core_web_sm")
        text = "Patient has pneumonia in the right lung."
        doc = nlp(text)
        for entity in doc.ents:
            print(entity.text, entity.label_)

    Note: The general English model may not recognize many medical entities. This is expected.




Why Use Medical Models?

    General NLP models are trained on news, books, and web text.

    Medical reports contain specialized terminology.

    Examples:

        Atelectasis
        Cardiomegaly
        Pleural effusion
        Pneumothorax

    Medical NLP models are trained specifically on healthcare data.

    Popular options include:

        SciSpaCy
        BioBERT
        ClinicalBERT
        BlueBERT

    Later in the course, we'll use these specialized models.

How NER Fits into Our Project
    PDF Report
        ↓
    Text Extraction
        ↓
    Cleaning
        ↓
    NER
        ↓
    Extract Diseases
    Extract Organs
    Extract Symptoms
    Extract Procedures
        ↓
    Embeddings
        ↓
    Vector Database
        ↓
    RAG
        ↓
    LLM Explanation

Hands-on Assignment 1

    Identify entities manually.

    Patient complains of fever and chest pain.

    CT Scan shows pneumonia in the left lung.

    Aspirin was prescribed.

Fill in the table:

    Word	Entity
    ?	Disease
    ?	Symptom
    ?	Symptom
    ?	Organ
    ?	Medication
    ?	Procedure


Hands-on Assignment 3

Given this report:

Chest X-ray

Findings:
Mild cardiomegaly.
Patchy opacity in the right lung.

Impression:
Possible pneumonia.

Medication:
Amoxicillin.

Extract all entities into JSON.



Mini Project

Write a Python program that:

Reads a medical report.
Converts it to lowercase.
Searches for:
Diseases
Symptoms
Organs
Displays the results.

Expected output:

Medical Entities Found
----------------------
Disease:
- Pneumonia

Symptoms:
- Fever

Organs:
- Lung


you have built a foundational understanding of Medical NLP and learned how to identify key information from medical reports.

Your AI pipeline now looks like this:

Medical PDF
      ↓
Text Extraction
      ↓
Cleaning
      ↓
Medical NLP
      ↓
Named Entity Recognition (NER)
      ↓
Structured Medical Data