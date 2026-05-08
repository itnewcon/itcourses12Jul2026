So far -> LLM basics
TOkens & Transformers
Prompt Engineering

Limiations of LLMs
    If you don't Understand Limiations, you can't build reliable AI systems.

What is Hallucination ?
    Ai gives wrong answers
    But says it confidently

Who is the CEO of Google in 1800 ?
    John

Model predicts patterns, not truth
No real understanding
No fact-checking

Wrong business decisions
Incorrect medical advice
Fake information

Limitation 2 - Context Window
    What is Context Window ?
        Maximum amount of text model can handle

        Model limmit = 8K tokens
        if input = 10k tokens

    Extra data is: Ignored or truncated

Problem:
    Long documents get cut
    Important info lost

Upload 100-page PDF
Ask question
    Model may miss important sections.


Limation 3 - bias ?
    AI reflects biases from training data

    Who is better at coding ?

    AI may give:
        Biased answer

        Trained on internet data
        Internet contains bias

Hands-On
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(prompt, system=None):
    messages = []

    if system:
        messages.append({"role": "system", "content": system})

    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content


# MENU
def main():
    print("\nDay 4 – LLM Limitations Lab")
    print("1. Hallucination Test")
    print("2. Reduce Hallucination")
    print("3. Context Window Test")
    print("4. Exit")

    choice = input("\nEnter choice: ")

    # 1. Hallucination Test
    if choice == "1":
        question = input("\nAsk tricky question: ")

        answer = ask_ai(question)

        print("\n AI Answer (may hallucinate):\n")
        print(answer)

    # 2. Reduce Hallucination
    elif choice == "2":
        question = input("\nAsk same question again: ")

        answer = ask_ai(
            question,
            system="You are a truthful assistant. If you are not sure, say 'I don't know'. Do not guess."
        )

        print("\nSafer Answer:\n")
        print(answer)

    # 3. Context Window Test
    elif choice == "3":
        print("\nGenerating long text...")

        long_text = "AI is transforming the world. " * 500  # long input

        answer = ask_ai(
            f"Summarize this text:\n{long_text}"
        )

        print("\nSummary:\n")
        print(answer)

    elif choice == "4":
        print("Goodbye")
        return

    else:
        print("Invalid choice")

    main()


if __name__ == "__main__":
    main()