Tool Calling in Agents

    In previous session, you built your first AI Agent
    Today, we make it powerful

    Right now, your agent can think
    Today it will learn to act using tools.

    This where AI moves from chatbot -> real-world problem solver



Learning Objectives
    By the end of this session, you will:
        Understand why tools are critical for agents
        Learn function calling (how agents use tools)
        Understand tool orchestration
        Build 3 real tools:
            Calculator
            Web search
            Python execution

Why Tools Matter
        Let’s be honest—LLMs alone are limited.
    They:
        Guess numbers
        Don’t have real-time data
        Can’t execute code
        Can’t access external systems        

Example:
    What is the current price of Bitcoin ?
        LLM:
            might guess

        Agent with tools:
            Call API -> gets real data -> return accurate answers

        Tools = Superpowers for Agents

        Without tools -> Smart assistants
        With tools -> Autonomous System


Types of Tools
    APIs (weather, stock, search)
    Databases
    Code execution
    File systems
    External apps

Function Calling (Core Concept)
    This is how an agent uses tools.    

    What is Function calling ?
        Instead of answering directly, the LLM:
            1. Decides a tool is needed
            2. Selects the correct function
            3. Passes arguments
            4. Executes it
            5. Uses the result

    Flow
        User Question
                 ↓
        LLM decides → "I need a tool"
            ↓
        Calls function with input
            ↓
        Tool executes
            ↓
        Result returned
            ↓
        LLM generates final answer


    Example:
        User:
            What is 45x78 ?

        Agent thinking:
            Thought: I should use calculator
            Action: calculator
            Input: 45x78

            Tool returns: 3510

Tool Orchestration
    What is Tool Orchestration ?
        using multiple tools in sequence to solve a problem

    Example:
        User:
            Find GDP of India and Calculate 10% of it

        Agent:
            Step 1 -> Search GDP
            Step 2 -> Extract Number
            Step 3 -> Calculate 10% ( Calculator Tool)
            Step 4 -> Return answer

        Agents don't just use tools - they coordinate them intelligently


Hands-On

    Practical: Build Tools + Agent
    We'll use:
        LangChain

    Step 1 - Install Libraries
        pip install langchain langchain-openai python-dotenv

    Step 2 - Setup LLM
        from langchain_openai import ChatOpenAI

        llm = ChatOpenAI(
            model="gpt-4o-min",
            temperature=0
        )

    Step 3 - Create Tools
        1. Calculator Tool
            def calculator(expression: str) -> str:
                try:
                    return str(eval(expression))
                except:
                    return "Error in calculation"


        2. Web Search Tool
            def web_search(query: str) -> str:
                if "bitcoin" in query.lower():
                    return "Bitcoin price is approx $65,000"
                return "No Data Found"

        3. Python Exeuction Tool
            def run_python(code: str) -> str:
                try:
                    exec_globals = {}
                    exec(code, exec_globals)
                    return str(exec_globals)
                
                except Exception as e:
                    return str(e)
            

    Step 4 - Wrap Tools
            from langchain.agents import Tool

            tools = [
                Tool(
                    name="Calculator",
                    func=calculator,
                    description="Useful for math calculations"
                ),
                Tool(
                    name="WebSearch",
                    func=web_search,
                    description="Useful for fetching real-time information"
                ),
                Tool(
                    name="PythonREPL",
                    func=run_python,
                    description="Executes Python code"
                )
            ]

    Step 5 - Initialize Agent
        from langchain.agents import initialize_agent, AgentType
        agent = initialize_agent(
            tools = tools,
            llm =llm,
            agent = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )

    Step 6 - Test Agent
        Example 1 - Calculator
            print( agent.run("What is 25 * 20?") )



python main.py


import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool

# Load API key
load_dotenv()

@tool
def calculator(expression: str) -> str:
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def web_search(query: str) -> str:
    query = query.lower()

    if "bitcoin" in query:
        return "Bitcoin price is approximately $65000"
    elif "india gdp" in query:
        return "India GDP is approximately $3.7 trillion"
    else:
        return "No data found"

@tool
def python_repl(code: str) -> str:
    try:
        local_vars = {}
        exec(code, {}, local_vars)
        return str(local_vars)
    except Exception as e:
        return str(e)

tools = [calculator, web_search, python_repl]


# Initialize LLM + Bind Tools
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)


def run_agent(user_input):
    messages = [
        {"role": "user", "content": user_input}
    ]

    while True:
        response = llm_with_tools.invoke(messages)

        if not response.tool_calls:
            print("\n Final Answer:")
            print(response.content)
            return response.content

        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            print(f"\n Agent decided to use: {tool_name}")
            print(f" Input: {tool_args}")

            selected_tool = next(t for t in tools if t.name == tool_name)
            result = selected_tool.invoke(tool_args)

            print(f" Output: {result}")

            messages.append(response)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "content": str(result)
            })



if __name__ == "__main__":
    run_agent("What is (25 * 16) + 100?")

    run_agent("What is the price of Bitcoin?")

    run_agent("Run Python code to print numbers from 1 to 5")

    run_agent("Find India GDP and calculate 10% of it")