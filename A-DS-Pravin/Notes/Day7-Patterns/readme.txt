Pipeline
    Take output from one step
    and pass it to next step

    x = "hello"
    x = x.upper()
    print(x)

    x = x + "!"
    print(x)

    x = "["+x+"]"
    print(x)

    HELLO
    HELLO!
    [HELLO!]


    name = " yuvan "
    name = name.strip()
    name = name.title()
    name = name + " Sir"

    print(name)

    AI agents use pipelines everywhere

    User Input -> LLM -> Tool -> Memory -> Final Anser


Pattern 2 - Filterd Batch
    Loop through items
    Keep only matchine ones

    cars = [ "", "", "", "" ]

    for c in cars:
        if c.startswith("B")
            print(c)

    Check every item -> Condition True ? -> Keep it


    result =  [ c for c in cars if c.startswith("B") ]
    print(result)


Pattern 3 - Dispatch / Lookup
    AI Agents
    LangChain
    APIs

    Use dictionary to choose function dynamically

    if action == "upper":
        ....

    elif action == "lower":
        ....

    actions = {
        "upper":str.upper,
        "lower":str.lower
    }

    result = actions["lower"]("hello")
    print(result)


Pattern 4 - Build Parallel Dict
    Create new dictionary from old dictionary

    prices = {
        "coffee":100,
        "tea":50
    }

    new_prices = {}

    for item, price in prices.items():
        new_prices[item] = price + 10

    print(new_prices)


    OR

    new_prices = { item:price+10 for item, price in prices.items() }