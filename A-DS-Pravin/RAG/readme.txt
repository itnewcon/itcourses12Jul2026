MODULE 6 – RAG + Knowledge Graphs


Build an AI assistant
    PDF Documents
    Vector Database
    Knowledge Graph
    LLM

What Knowledge Graph is
Why AI needs it
Nodes
Edges
Relationships
Difference between Database, Vector DB and Knowledge Graph

Part 1
    Traditional vector search may retrieve relevant documents, but a knowledge graph explicitly storess
    these links, making multi-hop reasoning easier

Part 2
    What is Knowledge ?

Part 3 
    Storing facts as rows

    Rahul -> Lives in -> pune -> Located in -> Maharashtra

    Database	    Vector DB	        Knowledge Graph
    Stores rows	    Stores embeddings	Stores relationships

Part 4
    Neo4j stores
        Nodes
        Relationships
        Properties

        instead of
            Tables
            Rows
            Columns

    Session 1
        Install Neo4j Desktop
        Create first graph
        Create
        Person
        Company
        city
        Connect them

    Session 2
        Create graph from scratch

    Install Neo4j
    Create database
    Create first node

    Create (p:Person {name:"Rahul"})

    Create Company
        CREATE(c:Company {name:"Infosys"})    

    Connect
        MATCH (p:Person{name:"Rahul"})
        MATCH (c:Company{name:"Infosys"})

        CREATE(p)-[:WORKS_AT]->(c)

    


