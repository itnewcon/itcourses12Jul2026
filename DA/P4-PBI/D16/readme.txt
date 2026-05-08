Till now, we cleaned data using Power Query and created visuals.

Show profit (not available help as column)
Show growth %
Show Total Sales dynamically

For this we use DAX (Data Analysis Expressions)

DAX is the formula language we used inside Power BI, which is part of Microsoft Analytics ecosystem

Think of DAX like Advanced Excel formulas + SQL logic combined.

Learning Objectives:
    Understand what is DAX
    Create Calculated Columns
    Create Measures
    Understand row vs filter context (Basic idea)
    Use SUM, COUNT, IF, DIVIDE

What is DAX ?
    DAX = Formula language used in Power BI :
        Calculations
        Business KPIs
        Dynamic aggregations
        Dashboard logic

sales_data.xlsx
| Order_ID | Product     | Category    | Sales | Cost  | Quantity |
| -------- | ----------- | ----------- | ----- | ----- | -------- |
| 1        | iPhone 14   | Mobile      | 80000 | 65000 | 1        |
| 2        | Samsung S23 | Mobile      | 70000 | 55000 | 1        |
| 3        | Dell Laptop | Laptop      | 65000 | 50000 | 1        |
| 4        | HP Laptop   | Laptop      | 60000 | 48000 | 1        |
| 5        | Earbuds     | Accessories | 3000  | 1500  | 2        |
| 6        | iPhone 14   | Mobile      | 80000 | 65000 | 1        |
| 7        | Earbuds     | Accessories | 3000  | 1500  | 3        |
    
Calculated Columns (Row Level Calculation)

What is calculated column ?
    works row by row
    stored inside table

Example 1 - profit column
    Model view -> new column
    profit= sales_data[Sales] - sales_data[Cost]

    Calculates profit for each row

    Example:
        Profit = Sheet1[Sales] - Sheet1[Cost]

Example 2 – Profit Category
    Table Tools -> New Column

    profit_category =
    IF(
        sales_data[Profit] > 20000,
        "High Profit",
        "Low Profit"

    )

    Example:
        Profit_Category = IF(Sheet1[Profit] > 20000, "High Profit", "Low Profit")


Measures (Aggregation Level Calculation)
    What is Measures    
        works on filtered data
        used in visuals
        dynamic calculation

    Example 1 - Total Sales Measure
        Got to New Measure
            Total Sales = SUM(sales_data[Sales])

    Example 2 – Total Profit Measure    
            Total Profit = SUM(Sales_Data[Profit])
    
    Example 3 – Profit Margin %
        Profit Margin % = 
        DIVIDE(
            [Total Profit],
            [Total Sales]
        )



Calculated Column vs Measure

Feature	    CalculatedColumn	    Measure
Level	    Row Level	            Aggregate   Level
Storage	    Stored in table	        Calculated dynamically
Use	        Categories, Flags	    KPIs, Totals



Load Dataset
    1. Home → Get Data → Excel
    2. Select Your Excel File -> Load

    Now dataset will appear on right side under Fields

Go to Data View
    Left Side Icons → Click Table Icon (Data View)
        Rows, Columns, Your data table

Create Calculated Column (Profit Column)
    Top Menu → Click New Column
    Formula bar will open → Type: Profit = Sales_Data[Sales] - Sales_Data[Cost]  [ enter key ]

    New Column → Profit created
    Each row now has profit value.

Create Measure (Total Sales) Report View
    Right Panel → Right Click Table Name → Click New Measure
    Type: Total Sales = SUM(Sales_Data[Sales])  [ Enter key ]




Assignment:
    Task 1: Calculated Columns
        Create:
            1. Profit
                Profit = Sales_Data[Sales] - Sales_Data[Cost]
            2. Profit Category
                Profit Category =
                IF(
                    Sales_Data[Profit] > 20000,
                    "High",
                    "Low"
                )
    Task 2: Measures
        1. Total Sales
            Total Sales = SUM(Sales_Data[Sales])
        2. Total Profit
            Total Profit = SUM(Sales_Data[Profit])
        3. Profit %
            Profit % =
            DIVIDE([Total Profit], [Total Sales])

    Task 3: Advanced Practice
        1. Total Quantity
            Total Quantity = SUM(Sales_Data[Quantity])
        2. Orders Count
            Total Orders = COUNT(Sales_Data[Order_ID])
        3. Average Sales
            Avg Sales = AVERAGE(Sales_Data[Sales])

    Task 4: Build Dashboard (Practice)
        Create these visuals:
            Cards:
                Total Sales
                Total Profit
                Profit %
                Total Orders

            Slicers:

                Category
                Region
                Date

        Charts:
            Bar Chart → Sales by Category
            Pie Chart → Sales by Region
            Line Chart → Sales by Date

    BONUS (INTERVIEW LEVEL)
        Try this:
            High Sales Flag
            High Sales =
            IF(Sales_Data[Sales] > 60000, "Yes", "No")

    What You Will Master
        After this dataset:
            DAX basics
            Measures vs Columns
            Dashboard building
            Real business logic









EXTRA

BEFORE START

Make sure:

Your dataset is already loaded ✅

You created Profit column ✅

🔶 STEP 7: Understand Measures (Practical Feel)

👉 First, go to Report View

Click 📊 chart icon (left side)

👉 On right side:

You will see your table: Sales_Data

👉 Now:

Drag Sales into blank canvas

👉 You will see:
👉 Sum of Sales automatically

💡 This is what Measure does:

It aggregates data (total, avg, etc.)

Changes with filters

🔶 STEP 8: Create Measure (Total Sales)

👉 Steps:

On right panel → find your table (Sales_Data)

Right-click on it

Click 👉 New Measure

👉 Formula bar will open (top)

👉 Type:

Total Sales = SUM(Sales_Data[Sales])

👉 Press Enter

What you see:

A new field with calculator icon 🧮

Name = Total Sales

👉 Now test it:

Click blank space

From Visualizations → select Card

Drag Total Sales into card

👉 🎉 You will see:
👉 361000

🔶 STEP 9: Create Measure (Total Profit)

👉 Same steps:

Right-click → New Measure

👉 Type:

Total Profit = SUM(Sales_Data[Profit])

👉 Press Enter

👉 Add another Card visual

Drag Total Profit

👉 🎉 Output:
👉 75000

🔶 STEP 10: Create Profit Margin %

👉 Again:

Right-click → New Measure

👉 Type:

Profit Margin % =
DIVIDE(
    [Total Profit],
    [Total Sales]
)

👉 Press Enter

👉 Add another Card

Drag Profit Margin %

👉 🎉 Output:
👉 ~ 0.207

👉 Make it better:

Click the card

Go to Format (paint roller icon 🎨)

Turn on Percentage

👉 Now shows:
👉 20.7%

🔶 STEP 11: See the MAGIC (Dynamic Filtering)

👉 Now we test real power 💥

Add Filter

Click Slicer visual

Drag Category

👉 Now you get filter like:

Mobile

Laptop

Accessories

👉 Click Mobile

🎉 Watch what happens:

Total Sales → changes

Total Profit → changes

Profit % → changes

👉 Everything updates automatically 🔥












    