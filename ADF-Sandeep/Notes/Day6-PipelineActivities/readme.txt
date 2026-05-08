Till now we have learned,
    How to create ADF
    How to connect to data (LS and Datasets)
    How to move data using Copy Activity

Today, we will make pipelines smart and dynamic

Today's topics:
    if condition
    foreach loop
    variables
    dynamic pipelines


    you will be able to create intelligent pieplines like real companies use.

Part 1 - What is Control Flow ?
    First understand this simple idea
    Control Flow = Decision making + Logic in pipeline

    if (condition) → do something
    loop - repeat tasks
    variable - store values

(Variable + If + ForEach)
Day 6 — FINAL COMPLETE PRACTICE

Goal: We will build ONE pipeline with:
    ✔ Variable
    ✔ If Condition
    ✔ ForEach Loop

# STEP 1 — Open ADF
    1. Go to [https://portal.azure.com](https://portal.azure.com)
    2. Open your Data Factory
    3. Click  Launch Studio 

# STEP 2 — Create Pipeline
    1. Click >  Author (✏️) 
    2. Click >  + → Pipeline 

    Rename:
        > Day6_ControlFlow_Final


# PART 1 — VARIABLE

    Step 3 — Create Variable
        1. Click empty canvas
        2. Right side →  Variables tab 
        3. Click >  + New 

        Fill:
            * Name → status
            * Type → String
            * Default Value → Start
            > (Auto saved, no OK button)
   
    Step 4 — Add Set Variable Activity
        1. Left panel → search:
            >  Set Variable 

        2. Drag to canvas

    Configure:
        Rename:
            > `Set_Status`

        Right side → Settings:
            * Variable Name → `status`
            * Value → Processing

# PART 2 — IF CONDITION
    Step 5 — Add If Condition
        1. Left panel → search:
            >  If Condition 

        2. Drag below Set_Status


    Step 6 — Connect
        > Drag arrow:
        Set_Status → If Condition


    Step 7 — Configure Condition
        Click If Condition → Settings
        Paste:
            @equals(1,1)
        

    Step 8 — TRUE Block
        Inside TRUE:
            * Add → Wait
            * Time → 5 sec
 
    Step 9 — FALSE Block
        Inside FALSE:
            * Add → Wait
            * Time → 1 sec


# PART 3 — FOREACH LOOP

Step 10 — Add ForEach
    1. Search:
        >  ForEach 

    2. Drag below If Condition

Step 11 — Connect
    > If Condition → ForEach

Step 12 — Configure Items (IMPORTANT)
    Click ForEach → Settings

    Click  Add dynamic content 

    Paste:
        @createArray('File1','File2','File3')

Step 13 — Add Activity Inside Loop
    Inside ForEach:
        * Add → Wait
        * Time → 2 sec

STEP 14 — RUN
    Click:
        >  Debug 

OUTPUT (WHAT HAPPENS)

1 Variable set → status = Processing
2 If Condition → TRUE → wait 5 sec
3 ForEach → runs 3 times
  → each time wait 2 sec

STEP 15 — CHECK

Go to:
    > Output / Monitor

You will see:
    ✔ Success
    ✔ Loop executed 3 times

FINAL UNDERSTANDING
| Concept      | Meaning           |
| ------------ | ----------------- |
| Variable     | Store value       |
| If Condition | Decision making   |
| ForEach      | Loop / repeat     |
| Dynamic      | Flexible pipeline |


REAL COMPANY USE
    Example:
        * 100 files → ForEach
        * Check file exists → If
        * Store filename → Variable

        > This is  real Data Engineering logic 

# YOU COMPLETED

    > Control Flow (Very Important Topic)
    > Used in Interviews + Real Projects






