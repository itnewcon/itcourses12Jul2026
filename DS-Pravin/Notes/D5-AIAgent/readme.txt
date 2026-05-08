Day 5 : What is an AI Agent ?

We have interacted with LLM like smart assistants.
But today we will make them smarter - capable of taking actions, using tools, 
remembering context, and solving multi-step problems

Think of it this way:
    An LLM can answer questions.
    An AI Agent can complete tasks

    That's a massive leap.

Learning Objectives
    By the end of this session, you will be able to:
        Understand what an AI agent is
        Differentiate between Agents, Workflows, and LLMs
        Learn the AI agent lifecycle
        Build your first AI agent using LangChain

What is an AI Agent ?
    An AI Agent is a software system that can:
        Understand goals
        Make decisions
        Use external tools
        Execute actions
        Observe outcomes
        Adapt based on results

    An AI Agent is an LLM with the ability to act.

    Unlike traditional chatbots, agents don't just respond - they think, decide,
    and perform.

    Find the latest stock price of Tesla and summarize recent news.

    A normal LLM might guess

    An AI Agent will:
        Understand the request
        Search stock data                    
        Fetch recent news
        Analyze results
        Generate a final response
    That's intelligence in action.

Agent vs Workflow
    Workflow	        Agent
    Fixed steps	        Dynamic steps
    Predefined path	    Decides path
    Predictable	        Adaptive
    Rule-based	        Reasoning-based    


Workflow Example
    Input → Validate → Process → Save → Output

    Every step is predetermined.

Agent Example
    Input → Think → Choose Tool → Execute → Observe → Repeat

    The path changes depending on the problem.    

    Workflow = GPS route
    Agent = Human Driver

    Human can reroute when roads are blocked
    That's agentic intelligence.

Agent vs LLM
    LLM	                AI Agent
    Generates text	    Takes actions
    Stateless	        Maintains state
    No tools	        Uses tools
    Single response	    Multi-step execution


Example
    LLM
    User: What's 245 × 678?
    LLM: 166110

    (Maybe right, maybe not.)

Agent
    User: What's 245 × 678?
    Agent:
    - Uses calculator tool
    - Computes exact answer
    - Returns 166110

    Much more reliable.

Why Do We Need Agents?
    LLM alon struggle with:
        Real-time information
        Complex reasoning
        External systems
        Long tasks
        Accuracy

    Agents solve these limitations by combining:
        LLM intelligence
        Tool usage
        Memory
        Planning

Components of an AI Agent
    An agent typically has:
        Brain (LLM)
        Tools
        Memory
        Planner
        Executor


Agent Lifecycle
    This is the heart of agentic systems
        Goal
          ↓
        Understand
           ↓
        Plan
          ↓
        Act
          ↓
        Observe
          ↓
        Reflect
          ↓
        Repeat
          ↓
        Complete


Step-by-Step
    1. Goal Understanding
        The agent interprets user intent.
        
        Example:
        "Book the cheapest flight to Delhi."


    2. Planning
        It breaks the task into smaller steps.
            Search flights
            Compare prices
            Select cheapest

    3. Tool Selection
        Chooses the right tools.

        Flight API
        Payment gateway

    4. Execution
        Runs actions.

    5. Observation
        Checks results.

    6. Reflection
        Determines whether more work is needed.

    7. Completion
        Delivers final output.        

Types of AI Agents
    Reactive Agents
    Planning Agents
    Tool-Using Agents
    Multi-Agent Systems
    Autonomous Agents

    Focus: Tool-Using Agents

Popular Agent Frameworks
    LangChain
    LangGraph
    AutoGen
    CrewAI

    Today we will use: LangChain

Practical: Build Your First AI Agent

Step 1: Install Dependencies
    pip install langchain langchain-openai python-dotenv

Step 2: Set Environment Variable
    import os
    os.environ["OPENAI_API_KEY"] = "your_api_key"

Step 3: Import Required Libraries
    from langchain_openai import ChatOpenAI
    from langchain.agents import initialize_agent, Tool
    from langchain.agents import AgentType

Step 4: Create a Simple Tool
    def calculator(expression):
        return str(eval(expression))

Step 5: Wrap Tool
    calc_tool = Tool(
        name="Calculator",
        func=calculator,
        description="Useful for solving mathematical calculations."
    )        

Step 6: Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

Step 7: Create Agent
    agent = initialize_agent(
        tools=[calc_tool],
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

Step 8: Run Agent
    response = agent.run("What is (245 * 678) + 100?")
    print(response)


Expected Output
    166210

How It Works Internally
    User Question
        ↓
    Agent Thinks
        ↓
    Chooses Calculator
        ↓
    Executes Tool
        ↓
    Gets Result
        ↓
    Returns Answer



Thought: I should use the calculator.
Action: Calculator
Action Input: (245 * 678) + 100
Observation: 166210
Final Answer: 166210


Assignment

    Build an agent that can:

    Perform calculations
    Convert text to uppercase
    Count words

    Hint: Create three tools.