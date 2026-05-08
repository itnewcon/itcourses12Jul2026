from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Common function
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


# ===========================
# MAIN PROGRAM (MENU)
# ===========================

def main():
    print("\n AI Prompt Playground")
    print("1. Q&A")
    print("2. Summarization")
    print("3. Code Generation")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        question = input("\nAsk your question: ")
        answer = ask_ai(
            question,
            system="You are a helpful teacher"
        )
        print("\n Answer:\n", answer)

    elif choice == "2":
        text = input("\nEnter text to summarize:\n")
        summary = ask_ai(
            f"Summarize the following text in 3 bullet points:\n{text}",
            system="You are a professional analyst"
        )
        print("\n Summary:\n", summary)

    elif choice == "3":
        task = input("\nEnter coding task: ")
        code = ask_ai(
            f"Write Python code for: {task} with comments",
            system="You are a senior Python developer"
        )
        print("\n Code:\n", code)

    elif choice == "4":
        print("Goodbye  ")
        return

    else:
        print("Invalid choice")

    # Loop again
    main()


if __name__ == "__main__":
    main()