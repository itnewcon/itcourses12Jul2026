PART 1 – Install Required Software

1. Install Python
    * Download from: [https://www.python.org](https://www.python.org)
    * install:
        Check “Add Python to PATH”

    Verify:
            python --version

2. Install VS Code
    Visual Studio Code
        * Install normally
        * Open VS Code

3. Install Extensions in VS Code
    Open Extensions (left sidebar) and install:
        * Python (by Microsoft)
        * Pylance

PART 2 – Create Project
    Step 1: Create Folder
        Create folder:
            agentic-ai-day1

    Step 2: Open Folder in VS Code
        * File → Open Folder → select folder

    Step 3: Open Terminal
        In VS Code:
            Terminal → New Terminal


PART 3 – Create Virtual Environment
    python -m venv venv

    Activate Environment
        venv\Scripts\activate


 PART 4 – Install Libraries
    pip install openai
    pip install transformers
    pip install python-dotenv

PART 5 – Add API Key (Important)
    Step 1: Create `.env` file
        Right click → New File → name:
        .env

    Step 2: Add API Key
        OPENAI_API_KEY=your_api_key_here


PART 6 – Day 1 Code (OpenAI Example)

    Create file:


    day1_openai.py




    Code:

    from openai import OpenAI
    import os
    from dotenv import load_dotenv

    load_dotenv()

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Write a short email for leave request"}
        ]
    )

    print("\n AI Response \n")
    print(response.choices[0].message.content)

    Run Code

    python day1_openai.py

    Output:

    * Proper leave email



PART 7 – Day 1 Task (Email + Summary)

    Modify code:

    python
    messages=[
        {"role": "user", "content": "Summarize: Artificial Intelligence is transforming industries..."}
    ]




PART 8 – Day 2 Code (Tokenization)
    Create file:
    day2_tokens.py

    Code:

    python
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

    text = "Artificial Intelligence is amazing!"

    tokens = tokenizer.tokenize(text)

    print("\nTokens:", tokens)
    print("Token Count:", len(tokens))

    Run:

    bash
    python day2_tokens.py




PART 9 – Day 2 Code (Transformer Demo)

    Create file:

    day2_transformer.py

    Code:

    python
    from transformers import pipeline

    generator = pipeline("text-generation", model="gpt2")

    result = generator(
        "AI is transforming the world because",
        max_length=30
    )

    print("\nGenerated Text:\n")
    print(result[0]['generated_text'])

    Run:

    bash
    python day2_transformer.py




PART 10 – Common Errors + Fix

    Error: Python not found

    ✔ Fix:

    * Reinstall Python with PATH checked



    Error: Module not found

    ✔ Fix:

    bash
    pip install openai transformers




    Error: API key not working

    ✔ Fix:

    * Check `.env`
    * Restart terminal



    Error: venv not activated

    ✔ Fix:

    bash
    venv\Scripts\activate




Final Project Structure


agentic-ai-day1/
│
├── venv/
├── .env
├── day1_openai.py
├── day2_tokens.py
├── day2_transformer.py




What Students Learn Here

* How to setup project ✔
* How to use API ✔
* How tokens work ✔
* How transformer generates text ✔



# 💡 Pro Teaching Tip

After setup:
Ask students to:

* Change prompt
* Change sentence
* Experiment



# 🚀 Next Step

If you want:
✅ I can give ready GitHub project for this
✅ Or Day 3 (Prompt Engineering) full hands-on with real exercises
✅ Or common interview questions from Day 1 & 2
