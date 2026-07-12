Medical Domain Understanding

Learning Goal
    Understand the different types of medical reports
    Learn how doctors structure reports
    Identify the most important sections for AI extraction
    Know which sections your Medical Imaging Report Assistant should focus on
    Break down a real medical report into meaningful components


Radiology Reports
    What are they ?
        Reports generated after imaging studies
        X-rays
        CT scans
        MRI scans
        Ultrasound
        Mammography

    Purpose
        Describe what is visible inside the body

    Chest X-Ray Report


Pathology Reports
    What are they ?
        Reports generated after examining tissues or cells

        Biopsy reports
        Cancer diagnosis reports
        Surgical diagnosis reports
            

    Determine disease at a microscopic level

    Speciman:
        Breast tissue Biopsy

        microscopic Findings:
        
    
Cardiology Reports
    Reports related to heart function

    ECG/ EKG

    FINDINGS:
        Left ventricular ejection fraction is 55%.
        No wall motion abnormalities.

        IMPRESSION:
        Normal systolic function.


    Most reports follow a predictable pattern.
        Patient Information
            ↓
        Examination
            ↓
        Findings
            ↓
        Impression
            ↓
        Conclusion

The Three Most Important Sections
    1. Findings
    What is it?

    The doctor's observations.

    "What do I see?"


    2. Impression
    What is it?

    The doctor's interpretation.

    "What do these findings mean?"

    3. Conclusion
    What is it?

    Final summary and recommendations.

    "What should happen next?"


How AI will use these sections

Findings        Describe observations   Extract abnormalities
Impression      Make diagnosis          Explain in plain English
Conclusion      Recommend action        Generate next steps

Sample Medical Report Breakdown
    EXAM:
        Chest X-ray

    FINDINGS:
        Cardiomediastinal silhouette mildly enlarged.
        Patchy opacity in right lower lobe.
        No pleural effusion.

    IMPRESSION:
        Findings suggest right lower lobe pneumonia.

    CONCLUSION:
        Clinical follow-up recommended.



Step 1: Findings Extraction
    {
        "findings": [
            "Cardiomediastinal silhouette mildly enlarged",
            "Patchy opacity in right lower lobe",
            "No pleural effusion"
        ]
    }

Step 2: Abnormality Detection
    {
        "abnormalities": [
            "Cardiomegaly",
            "Possible pneumonia"
        ]
    }    

Step 3: Plain English Explanation
    Your chest X-ray suggests a possible lung infection
    called pneumonia. Your heart appears slightly
    larger than normal. There is no fluid around
    your lungs.


Follow-Up Questions
    How severe is the pneumonia
    Do i need antibiotics?
    is the enlarged heart concerning?
    should i undergo additional tests?





Hands-On Activity

    Create a file:
        data/sample_report.txt

    Paste:

        EXAM:
            Chest X-ray

            FINDINGS:
                Cardiomediastinal silhouette mildly enlarged.
                Patchy opacity in the right lower lobe.
                No pleural effusion.

            IMPRESSION:
                Findings suggest right lower lobe pneumonia.

            CONCLUSION:
                Clinical follow-up recommended.

    Task

        Read the report and manually identify:
            Findings
            Impression
            Conclusion
            Patient Questions


Assignment 1: Identify Report Type
    Problem Statement
        Read the following reports and identify whether they are:
            Radiology
            Pathology
            Cardiology

    Report A
        EXAM:
        CT Chest

        FINDINGS:
        A 2 cm pulmonary nodule is seen in the upper lobe.
        No pleural effusion.

        IMPRESSION:
        Suspicious pulmonary nodule requiring follow-up.

    Report B
        SPECIMEN:
        Colon biopsy

        MICROSCOPIC FINDINGS:
        Adenocarcinoma identified.

        DIAGNOSIS:
        Moderately differentiated adenocarcinoma.

    Report C
        FINDINGS:
        Ejection fraction is 60%.
        No significant valvular abnormalities.

        IMPRESSION:
        Normal cardiac function.

    Your Task
        Report	Type
        A	?
        B	?
        C	?


Identify Findings
    Problem Statement
        Extract only the Findings.

    EXAM:
        Chest X-ray

    FINDINGS:
        Patchy opacity in the left lower lobe.
        Mild cardiomegaly.
        No pleural effusion.

    IMPRESSION:
        Possible pneumonia.


Identify Impression
    Problem Statement

    Identify the doctor's interpretation.

    FINDINGS:
    Small left pleural effusion.

    IMPRESSION:
    Findings suggest congestive heart failure.


Findings vs Impression
    Problem Statement

    Classify each statement.

    Statement	                Findings / Impression
    Mild cardiomegaly noted	        ?
    Findings suggest pneumonia	    ?
    No pleural effusion	            ?
    Likely metastatic disease	    ?



Detect Abnormal Findings
    Problem Statement
        Identify abnormalities.

    FINDINGS:
        No pleural effusion.
        Patchy opacity in the right lower lobe.
        Fracture of the sixth rib.
        Heart size normal.


Medical Terminology Matching
Problem Statement
    Match the term with its meaning.

    Term	        Meaning
    Cardiomegaly	?
    Effusion	    ?
    Lesion	        ?
    Fracture	    ?

Meanings
    A. Broken bone
    B. Enlarged heart
    C. Abnormal tissue
    D. Fluid accumulation        

Convert Report into JSON
    Problem Statement
    Convert the report into structured data.

    EXAM:
    Chest X-ray

    FINDINGS:
    Patchy opacity in right lower lobe.
    No pleural effusion.

    IMPRESSION:
    Right lower lobe pneumonia.

    CONCLUSION:
    Clinical follow-up advised.    

Patient-Friendly Explanation
    Problem Statement

    Rewrite the impression in simple English.

    IMPRESSION:
    Findings suggest right lower lobe pneumonia.    


Complete Report Analysis
    Problem Statement
    Analyze the report.

    EXAM:
    Chest X-ray

    FINDINGS:
    Mild cardiomegaly.
    Patchy opacity in the right lower lobe.
    No pleural effusion.

    IMPRESSION:
    Possible pneumonia.

    CONCLUSION:
    Clinical follow-up recommended.
    
    Your Tasks
        Identify report type.
        Extract findings.
        Identify abnormalities.
        Extract impression.
        Extract conclusion.
        Explain in simple English.
        Generate doctor questions.    