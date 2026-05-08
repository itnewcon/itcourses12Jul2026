What is HC ?
    HC groups data step by step like a family tree.

    K-Means - we decide clusters upfront

    Instead of deciding clusters upfront  (like K-Means), it:
        starts with every data point as its own cluster
        gradually merges closest clusters
        froms a tree structure (Dendrogram)

    Student Grouping in a College.
        Study Hours
        Attendance

    HC:
        Groups very similar students first
        Slowly merges similar groups
        Finally forms large student groups

        No need to specify k initially
        You visually decide clusters.

Types of Hierarchical Clustering
    Agglomerative
        Bottom-up
        Each point -its own cluster
        Merge until one cluster remains

    Divisive
        Top-down
        One big cluster -> Split into smaller ones

Where is Hierarchical Clustering Used?
    Custer segmentation
    Document grouping
    Image segmentation
    Bioinformatics (DNA clustering)


Hierarchical Clustering model
Real CSV dataset
Flask web app
Predict cluster for new input
Deploy-ready design (Azure compatible)


Create a project folder:
    PS C:\vat\StudentsWorkspace\courses\DS-Statistics> cd .\Notes\ML\M7-HC\prj\   

Install Virtual Environment
    PS C:\vat\StudentsWorkspace\courses\DS-Statistics\Notes\ML\M7-HC\prj> python -m venv venv

Activate VENV
    PS C:\vat\StudentsWorkspace\courses\DS-Statistics\Notes\ML\M7-HC\prj> .\venv\Scripts\activate


Step 1: Dataset [ create data folder and students.csv file ]
    data/students.csv

Step 2: Install Libraries
    (venv) PS C:\vat\StudentsWorkspace\courses\DS-Statistics\Notes\ML\M7-HC\prj> python -m pip install pandas flask numpy scikit-learn scipy matplotlib gunicorn

Step 3: Train HC Model
    HC does not learn like supervised models,
        train model
        save cluster labels logic
        use same parameters during prediction
        


Student 0 -> 11, 40
Student 1 -> 12, 45

    Distance =  sqrt( sqr(x2-x1) + sqr(y2-y1) )

    X = StudyHours
    y = Attendance

        12-11 = 1
        45-40 = 25

        26  = 5.1

        Distance between (11,40) and (12,45) = 5.10

        two students are very similar, they will merge early in the
        Dendrogram.



        Distance between (20,90) and (11,40) = 50.8

        
