
MCP Model Context Protocol

Part 1 - The Problem MCP Solves

    if you build AI agent
        user asks: check today's weather

    agent needs weather API


        another user asks: Read Customer data
        agent needs database

        another asks:
            Read Github repository
            Agent needs GitHub API
    
    Agent
    |
    +--- Weather API
    |
    +--- Database API
    |
    +--- GitHub API
    |
    +--- Slack API
    |
    +--- Email API

MCP provides one standard way.
for AI to communicate with tools


It allows LLMs, Agents, Applications, Tools to communicate using a common standard

Instead of:
    Agent learns every tool separately
    MCP allows:
        Agent talks to MCP
        MCP talks to tools

        Agent
        |
        MCP
        |
        +--- GitHub
        +--- Slack
        +--- Database
        +--- Files




Hands-On 1
    Create Project
    Open VS Code

    Create folder:
    day11_mcp

    Open terminal:
        mkdir day11_mcp
        cd day11_mcp

        Create file:
        simple_mcp.py

    Step 1 – Create Tools
        def weather_tool(city):

            return f"Weather in {city}: 30°C"


        def stock_tool(symbol):

            return f"{symbol}: $150"

        Explanation

        These are tools.

        In real MCP:

        GitHub Tool
        Database Tool
        File Tool

    Step 2 – Create Tool Registry
        TOOLS = {

            "weather": weather_tool,

            "stock": stock_tool
        }

        Explanation

        This is similar to MCP Server exposing tools.

        Visual

        MCP Server

        weather
        stock
    Step 3 – Create Client
        tool_name = "weather"

        tool = TOOLS[tool_name]

        result = tool("Mumbai")

        print(result)

        Output

        Weather in Mumbai: 30°C

    What Happened?

    Client requested:
        weather

        Registry found:
            weather_tool

            Tool executed.

            Result returned.

            Exactly MCP idea.

    Visual Flow
        Client
        |
        Request weather
        |
        Registry
        |
        weather_tool()
        |
        Result





Hands-On 2 – Mini MCP Server

    Create:
        mcp_server_demo.py

    Code

        class MCPServer:

            def __init__(self):

                self.tools = {}

            def register_tool(
                self,
                name,
                func
            ):

                self.tools[name] = func

            def execute(
                self,
                tool_name,
                argument
            ):

                if tool_name not in self.tools:

                    return "Tool Not Found"

                return self.tools[tool_name](argument)

    Create Tools
        def weather(city):

            return f"Weather in {city}: 30°C"


        def stock(symbol):

            return f"{symbol}: $150"

    Create Server
        server = MCPServer()

        server.register_tool(
            "weather",
            weather
        )

        server.register_tool(
            "stock",
            stock
        )

    Client Call
        result = server.execute(
            "weather",
            "Mumbai"
        )

        print(result)

    Output
    Weather in Mumbai: 30°C



