Introduction to LLMs
    Theory
        What are LLMs?
        Real-world use cases

    Practical
        Install
            Python env
            VSCode
        Run first API call
    
    Task
        Generate:
            Email
            Summary
        
LLMs are Large Language Models (LLMs)
    You will understand what LLM are
    You will see use cases
    You will run your first AI program

What are LLMs ?
    It is an AI model trained on massive amounts of text data like books, websites, code, conversations.
    LLM=AI that understands and generates human Language

    Example:
        If i ask:
            Write an email for leave request ?
                LLM can generate:
                    Proper grammar
                    Formal tone
                    Complete structure
                

        It doesn't think like humans
        it predicts the next word based on patterns

        I am going to the ___

        office, market, school

    
Use Cases:
    Now lets see where LLMs are used in real life:
        1. Software Development
            Code generation
            Debugging
            Documentation
        
        2. Customer Support
            Chatbots
            Auto replies
            Ticket resolution
        
        3. Data & Business
            Report generation
            Data summarization
        
        4. Content Creation
            Emails
            Blogs
            Social Media Posts

        5. Healthcare
            Medical Summaries
            Research Help

        Anywhere there is text -> LLM can help.

    
Practical Setup

Install Python
    Download and Install
        Check Add Python to PATH while installing

        python --version


Install VSCode

Install Required Libraries
    Open Terminal:
        intall virtual environment
            python -m venv venv 

        activate it
            venv/scripts/activate
        
        pip install openai
        pip install python-dotenv

First API Call     
    Now we will run our first AI program
        OpenAI Platform
            Create API Key
        
    from openai import OpenAI

    client = OpenAI(api_key="")
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        message=[
            {"role":"user","content":"Write a short email for leave request"}
        ]
    )

    print(response.choices[0].message.content)

    You will see AI generating email instantly.

Task 1: Generate Email
    Prompt: Write a professional leave email for 2 days

Task 2: Generate Summary
    Summarize this: anything you like


Summary:
    Today you learned:
        What LLMs are
        Where they are used
        How to run your first AI program

    From tomorrow, we go deeper into:

        Tokens
        Transformers
        Prompt engineering

    This is where things get really interesting