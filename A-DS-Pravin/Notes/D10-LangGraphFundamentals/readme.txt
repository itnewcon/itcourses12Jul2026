Stateful Agents, Graph Workflows, Nodes & Edges

AI Agent : LLM + Tools + Memory
Tool Calling: Agent ->  Calculator Tool
                        Web Search Tool
                        Python Tool

Memory: Agent + Chat History + Persistent Memory


LangGraph
    framework used to build:
        ChatGPT like agents
        Multi-step reasoning systems
        Multi-agent workflows
        Production AI Systems

Problem:
    Analyze sales data and generate report

    Agent needs:
        Step 1 -> Collect Data
        Step 2 -> Analyze Data
        Step 3 -> Create Report
        Step 4 -> Return Answer

    Solution:
        Use Graphs

    What is LangGraph?
        building:
            Stateful
            Multi-Step
            AI Workflows

    LG Knows:
        Start Node
        Edges
        End Node

    Start -> Research -> Analysis -> Report -> End

    Today we learn:
        State
        Node
        Edge
        Workflow
        MultiStep Reasoning

    State:
        State means:
            Shared information
            that flows through graph

        state = {
            "question":"What is AI?",
            "research":"",
            "answer":""
        }

        Node 1
            State

            Node 2
                State
                Node 3

        Every node can:
            Read state
            Update state
            Pass State


        Initial State:
            {
                "number":10
            }

            Node 1
             numer += 5

            New State
            {
                "number"=15
            }

    Nodes:
        Node = Work Unit
        One Task
        One Function

        Research Node
        Analysis Node
        Summary Node


    def research_node(state):
        state["research"] = "AI is a field of computer science"
        return state

    Node receives:
        state
    
    Node returns:
        updated state

Edges
    connecion between nodes

    Research -----> Analysis
    Arrow is edge

    Node A -----> Node B

    LangGraph uses edges to decide
        What runs next ?

workflow
    Workflow means:
        Multiple nodes connected together

        Question -> Researh -> Analysis -> Summary -> Answer

Normal LLM:
    Question -> Answer

    LangGraph
        Question -> Research -> Analysis -> Reasoning -> Answer

    This produces better responses

def node1(state):

    print("Node1 Running")

    state["number"] += 5

    return state


def node2(state):

    print("Node2 Running")

    state["number"] *= 2

    return state


state = {
    "number": 10
}

state = node1(state)

state = node2(state)

print(state)

Output

Node1 Running
Node2 Running

{'number': 30}                    





pip install langgraph
pip list

Hands-On Lab 2
First LangGraph Workflow

from typing import TypedDict
from langgraph.graph import StateGraph

class GraphState(TypedDict):
    number: int

def add_five(state):
    print("Add Five Node")
    state["number"] += 5
    return state

def mul_two(state):
    print("Multiply Node")
    state["number"] += 2
    return state

builder = StateGraph(GraphState)
builder.add_node("add",add_five)
builder.add_node("multiply",multiply_two)
builder.set_entry_point("add")
builder.add_edge("add","multiply")
graph = builder.compile()


result = graph.invoke({
    "number":10
})

print(result)





