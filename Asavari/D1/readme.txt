S1 - Project Setup + Environment

Project Structure
    app/  UI
    backend/   Core AI Logic
    data/      PDFs/ dataset
    models/     saved models
    utils/   helper functions
    rag_pipeline/    RAG implementation
    requirements.txt  dependencies
    main.py   entry point


Why this structure matters ?
    UI is separate from AI logic
    AI logic is modular
    Data is isolated
    Everything is reusable and scalable

    This is how production AI systems are built


Install Required Tools

1. Install Python

2. Install VSCode

create folder medical-ai-assistant
open it in VSCode

3. Create VENV

4. Install Required Libraries
    pip install numpy pandas flask streamlit tranformers langchain sentence-tranformers

    numpy - numerical processing
    pandas - data handling
    flask - backend api
    streamlit - UI dashboard
    tranformers - LLM models
    langchain - RAG pipelines
    sentence-tranformers - embeddings

5. pip freeze > requirements.txt
    this helps in:
        deployment
        team collaboration 



7. Create Project Files
    medical-ai-assistant
        main.py
        app.py
        backend.py
        requirements.txt

    main.py    
        print("medical ai assistant project started")

    app.py
        import streamlit as st
        st.title("")
        st.write("")


    streamlit run app.py

    Browser opens
    You see the output
    







