Transformers and Tokens
    Yesterday we learned,
        What LLMs are
        How to run first AI program

    Today we go deeper into:
        How LLMs actually work internally
        What are tokens
        What is a Transformer


What is a TOken ?
    A token is a small piece of text.

    it can be:
        A word
        Part of a word
        Even punctuation

    Sentence:
        I love AI

    Tokens might be:
        I
        Love
        AI

    But sometimes:
        unbelievable
    
    un
    believ
    able

    LLM does not see text
    it sees tokens


Why Tokens matter ?
    Cost
        API pricing is based on tokens
    Context Window    
        Model has token limit (8K, 32K)

    Performance
        More tokens = slower + expensive

TOkenization
    Lets see tokens in action        

    Install library:
        pip install transformers

    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
    text="I love learning AI"
    tokens = tokenizer.tokenize(text)
    print("Tokens:",tokens)
    print("Token Count:",len(tokens))

    This is how model reads text interanlly.

    Change Sentence to: Artificial Intelligence is amazing
        Check: Token COunt
        Token breakdown


Transformers (high level)
    Now the most important concept: 
        Transformer Architecture

    Transformer = model that understands context using attention

    Problem with old models:
        Read text one by one
        Forget long context

    Transformer solves this using:
        Attention mechanism

    Attention ? model focusses on important words.

    The cat sat on the mat because it was tired
    What was tired ? model uses attention: it refers to "cat"

    That's Attention.


Demo - Simple Transformer Use

from transformers import pipeline
generator = pipeline("text-generation",model="gpt2")
result = generator("AI is transforming the world because", max_length=30)
print(result[0]['generated_text'])

It predicts next tokens step by step.

Yesterday:
    Gave prompt

Today:
    That prompt -> converted tokens
    Tokens -> Processed by transformer
    Transformer -> Predicts next token
    Output -> Converted back to text

That’s how LLM works internally


6. Practice Tasks
    Task 1: Token Experiment
            Try 3 sentences
            Compare token counts
    Task 2: Prompt Size Test
            Short prompt vs long prompt
            Observe output difference
    Task 3: Generator Test
            Change prompt:
            “Python is useful because”

7. Closing
    “Today you learned:
        ✔ What are tokens
        ✔ Why tokens matter
        ✔ What is transformer
        ✔ How attention works