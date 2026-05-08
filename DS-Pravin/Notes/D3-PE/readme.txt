Prompt Engineering
    What LLMs are
    Tokens + Transformers

    Today is the most important day: PE
    This is the skill that separates: Beginner vs AI Engineer

What is PE ?
    PE = Writing better instructions for AI
    Better prompt = Better output


    Example:
        Write email - Bad prompt

    Good Prompt:
        write professional leave email for 2 days due to fever, keep it polite and short.

    Same AI, different result!

Zero-shot vs Few-shot
    Zero-shot Prompt
        No examples given
        Example:
            Write a summary of this paragraph
            Fast but less accurate sometimes
    
    Few Shot Prompt
        Give examples before asking

        Example:
            Example 1:
                Input: I love AI
                Output: Positive

            Example 2:
                Input: I hate bugs
                Output: Negative

            Now Classify:
                Input: I enjoy coding
                Output:
            
            More accurate
            Uses more tokens

        Use few-shot when:
            Task is complex
            Output format matters

4. System Prompts
    System prompt = AI's personality + rules

    messages = [
        {"role": "system", "content":"You are a professional HR assistant"},
        {"role": "user", "content": "Write a leave email"}
    ]            

    Output becomes:
        Formal
        Professional

    Without system prompt:
        Random tone
        Less control

    
5. Prompt Patterns
    Pattern 1: Instruction + Context
        Summarize the following text in 3 lines : <text>

    Patter 2: Role-based Prompt
        You are a senior python developer. Explain this code: 

    Pattern 3: Step-by-step 
        Solve step by step: 
    
    Pattern 4: Output format control
        Give answer in JSON format :

    Be:
     Clear
     Specific
     Structured


Practical - Build Prompts
    Now let's write real Prompts
    prompts.py

    from openai import OpenAI
    import os
    from dotenv import load_dotenv

    load_dotenv()

    client = OpenAI(api_key = os.getenv("OPENAI_API_KEY))

    def ask_ai(prompt, system=None):
        messages = []

        if system:
            messages.append({"role":"system", "content": system})
        
        messages.append({"role":"user","content": prompt})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        return response.choices[0].message.content

    
    Task 1 - Q&A Prompt
        print( ask_ai("What is Python? Explain in simple terms."))

        improve it:

        print( ask_ai(
            "Explain Python in simple terms with examples",
            system="You are a friendly teacher"
        ))

    Task 2 - Summarization
        text = "Artificial Intelligence is transforming industries..."
        print(ask_ai(f"Summarize this:\n{text}"))

        Improved Prompt:
            print(ask_ai(
                f"Summarize the following text in 3 bullet points: \n {text}",
                system="You are a profesional analyst"
            ))

        
