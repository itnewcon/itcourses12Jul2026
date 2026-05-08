Process Multiple Files Using ForEach

Step 0 — What we are building
    till now we processed one file at a time 

    But in real companies:
        We get multiple files

        Example:
            sales.csv
            sales2.csv

        We don’t want 2 pipelines 
        We use ForEach loop




STEP 1 — Open ADF
    Go to https://portal.azure.com


    --- Create Data Factory and Create Container

            CREATE STORAGE ACCOUNT

                Step 4 — Create Storage
                    In Azure Portal:
                    * Click Create Resource
                    * Search: Storage Account

                    Fill:
                    * Name → `mystvishalstorage` (unique)
                    * Region → same as ADF
                    * Performance → Standard

                    Click Create

                Step 5 — Create Containers
                    Go to Storage:
                        Data storage → Containers

                    Create:
                        #Container 1:
                            inputfiles

                        #Container 2:
                            outputfiles


                Step 6 — Upload Files
                    Upload inside `inputfiles`:
                        * sales.csv
                        * sales2.csv


                            
            PART 3 — CREATE LINKED SERVICE

                Step 7 — Go to ADF
                    ADF Studio → Manage (⚙️) → Linked Services → + New


                Step 8 — Configure
                    * Type → Azure Blob Storage
                    * Name → `LS_BlobStorage_ForEach`
                    * Auth → Account Key
                    * Select storage → `mystvishalstorage`

                    Click Test Connection → Create


    ----END


    Open Data Factory
    Click Launch Studio

STEP 2 — Create Pipeline
    Click Author
    Click + → Pipeline
    Rename:
        Assignment3_ForEach_Pipeline

STEP 3 — Create Dataset
    Why?
    Dataset represents file
    Click + → Dataset

    Select:
        Azure Blob Storage → Delimited Text

    Fill:
        Name → Dataset_ForEach
        Linked Service → your storage
        Container → inputfiles

        Click OK

STEP 4 — Add Dataset Parameter
    Open dataset
    Go to Parameters tab
    Click + New
    Fill:
        Name → fileName

STEP 5 — Use Dynamic File Name
    Go to Connection tab
        File name → click Add dynamic content
    Paste:
        @dataset().fileName

    Click OK
    - Dataset will accept file name dynamically-

STEP 6 — Add ForEach Activity
    Go to pipeline
    Left side → search:
        ForEach
    Drag it to canvas

STEP 7 — Configure ForEach Items
    Click ForEach → Settings
    Click Add dynamic content
    Paste:
        @createArray('sales.csv','sales2.csv')

    Click OK
    - Loop will run 2 times (one for each file)

STEP 8 — Add Copy Activity INSIDE Loop
    Click inside ForEach box
    Click +
    Add Copy Data

    Rename:
        Copy_Multiple_Files

STEP 9 — Configure Source
    Click Copy Activity
    Go to Source tab
    Select dataset:
        Dataset_ForEach

STEP 10 — Use Current File Name
    VERY IMPORTANT STEP
    Dataset Properties:
        fileName: @item() [ value ]
    In dataset parameter:
        Click Add dynamic content

    Paste:
        @item()

    - @item() means current file in loop-

Step 11 — Create Sink Dataset

        -Go to Sink tab → + New

        Choose:
            -Azure Blob → Delimited Text
                Fill:
                    Name:
                        Output_ForEach
                    Linked Service:
                        LS_BlobStorage
                    Container:
                        outputfiles
                    File name:
                        output_foreach.csv
                    Select None
            -Click Create
            Ignore schema error

STEP 11 — RUN PIPELINE  
    Click:
        Debug

WHAT WILL HAPPEN
    Loop runs:
        First run → sales.csv
        Second run → sales2.csv

VERIFY OUTPUT
    Go to:
        Storage → outputfiles

You will see:
    output.csv

FINAL RESULT
    -Both files processed
    -Same pipeline used
    -Loop working correctly

FINAL UNDERSTANDING
    ForEach → Loop
    @createArray → List of files
    @item() → Current file

IMPORTANT CHECK
    Make sure files exist:
        sales.csv
        sales2.csv

    Both must be uploaded in inputfiles

COMMON ERRORS
    Wrong expression (string vs array)
    Missing files
    Not using @item()

YOU COMPLETED
    Multi-file processing using loop
    Very important for real projects


NO COST
DISABLE TRIGGERS (IMPORTANT)

Go to:

ADF Studio → Manage (⚙️) → Triggers

Check:

All triggers should be:

Stopped

✔ Prevents automatic runs
✔ No hidden cost




DELETE RESOURCE GROUP (100% FREE)

If you want guaranteed zero billing:

Go to:
Microsoft Azure Portal

Steps:

Open Resource Group (e.g., ADF-RG)
Click Delete resource group
Type name → Confirm

✔ Deletes:

Data Factory
Storage Account
Everything

✔ Cost = ₹0

BEST PRACTICE (WHAT I RECOMMEND)

For learning:

✔ Keep resources
✔ Don’t run pipeline
✔ Disable triggers

For zero billing:

✔ Delete Resource Group


