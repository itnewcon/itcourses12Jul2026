Session 9 - Memory in Agents

A memory-enabled AI agent that:
    Remembers previous conversation
    Uses context in future responses
    Still uses tools (calculator, etc)
    Maintains chat history


Our agent could:
    Use Calculator
    Use Web Search
    Execute Python

Core Concept
    Memory = Context across interactions

    Without memory: LLMs no memory by default
        User: My name is Praveen
        User: What is my name?
        Agent: I don't know

    With memory:
        Agent: Your name is Praveen

    
    Types of Memory
        Short-term  - Current Conversation
        Long-termn  - Stored across sessions (DB, Vector store)

    Today: Short-term memory (chat history)

How Memory Works Internally
    User Input
        previous messages (Memory)
            LLM (with context)
                Tool (if needed)
                    Response
                        Store in Memory


AI Agent Example:
    User: My Name is Praveen

    Agent stores:
        {
            "name":"Praveen"
        }

Long Term Memory:
    Memory stored permanently.

        Conversation
            |
        Save Memory
            |
        Database
            |
        Future Session
            |
        Load Memory

Conversation State
    What is State ?
        State means: Current information about conversation
        


Goal: Build an AI chatbot
    1. Remembers conversation
    2. answers questions
    3. performs calculations

    Step 1: Create Project Folder
        AI-MemoryAgent

    Step 2: Open VSCode and Terminal
        python -m venv venv

    Step 3: Activate VENV
        venv/Scripts/activate

    Step 4: Install Required Libraries
        pip install lanchain langchain-openai python-dotenv

        Wait till finishes

    Step 5 - Create ma-model.py

    Step 6 - Create .env file
        OPENAI_API_KEY=your_api_key_here

    Step 7 - Example
        from dotenv import load_dotenv
        from lanchain_openai import ChatOpenAI
        from langchain.tools import tool

        load_dotenv()

        @tool
        def calculator(expression: str) -> str:
            try:
                return str(eval(expression))
            except Exception as e:
                return f"Error: {str(e)}"
        
        tools = [calculator]

        llm = ChatOpenAI(
            model ="gpt-4o-mini",
            temperature=0
        )

        llm_with_tools = llm.bind_tools(tools)

        chat_memory = []

        def run_agent(user_input):
            global chat_memory

            chat_memory.append({
                "role":"user",
                "content": user_input
            })

            while True:
                response = llm_with_tools.invoke(chat_memory)
                if not response.tool_calls:
                    print("Bot:",response.content)

                    chat_memory.append({
                        "role":"assistant",
                        "content":response.content
                    })

                    return
                
                for tool_call in response.tool_calls:
                    tool_name = tool_call["name"]
                    tool_args = tool_call["args"]
                    print(f"Tool used {tool_name}")
                    print(f"Input: {tool_args}")

                    selected_tool = next(
                        t for t in tools if t.name == tool_name
                    )

                    result = selected_tool.invoke(tool_args)

                    print(f"Output: {result}")

                    chat_memory.append(response)

                    chat_memory.append({
                        "role":"tool",
                        "tool_call_id":tool_call["id"],
                        "content": str(result)
                    })


        while True:
            user_input = input("Your: ")

            if user_input.lower() == "exit":
                break
            
            run_agent(user_input)

        

    Step 8 - Run Project





