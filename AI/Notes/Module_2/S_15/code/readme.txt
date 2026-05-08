Download from python official website
    - check Add path to environment

Install VS Code
    Download VSCode
    Open VSCode

Install Required VS Code Extensions
    Open VS Code → Left side Extensions icon
        3 extension
            Python
            Jupyter
            Pylance
Create Project Folder (Code)
    open folder in VSCode File->Open Folder -> Select project folder (code)

Create Virtual Environment (Venv)
    Create venv
        python -m venv venv

        Folder created:
            code
            ├── venv

    Activate Virtual Environment
        Windows:
            venv\Scripts\activate
        
        You should see:
            (venv)
            at the beginning of terminal

        macOS:
            source venv/bin/activate
        
Install Jupyter inside Venv
    Still inside (venv) terminal:
        pip install jupyter ipykernel

Tell jupyter to Use This VENV as Kernel       
    python -m ipykernel install --user --name=venv --display-name "PythonAI-(venv)"

    [This registers your venv as a Jupyter kernel]

Create Jupyter Notebook in VS Code
    In VS Code:
        Right click → New File
        Name it:
            demo.ipynb
            VS Code will automatically open Jupyter Notebook UI    

Select Python Interpreter
    Select Interpreter
        ctr + shift + p
        Python: Select Interpreter
            Choose - PythonAI-(venv)
        
        This links VS Code → venv

Re-Running Cells
    Order matters in Jupyter.
    Always run from top to bottom

Why AI engineers love jupyter
    Easy experimentation
    Perfect for data analysis
    Ideal for ML & DL
    Great for presentations & demos            

Usage:
    Google Colab
    Kaggle notebooks
    Research labs
    Data science teams   

Summary:
    Jupyter Notebook is interactive
    Combines code, text, and output    
    Ideal for AI experiments 
    