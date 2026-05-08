Perfect 👍 — now we’ll build a **FULL MINI PROJECT (Industry Level)** from **absolute ZERO**, no assumptions.
👉 This will combine everything you learned (Day 1 → Day 9).

---

# 🚀 🎯 MINI PROJECT — End-to-End ETL Pipeline

---

# 🎤 🧾 Problem Statement (Explain in class)

“Company receives daily sales data in CSV files.
We need to:

✔ Process multiple files
✔ Clean & transform data
✔ Calculate total revenue
✔ Store processed data in output folder
✔ Automate pipeline”

---

# 🧠 FINAL FLOW

```text
Input Files → Data Flow (Clean + Transform) → Aggregate → Output → Trigger → Monitor
```

---

# 🟢 PART 1 — Create Storage (START FROM ZERO)

---

## STEP 1 — Open Azure Portal

👉 [https://portal.azure.com](https://portal.azure.com)

---

## STEP 2 — Create Storage Account

* Resource Group → `rg-etl-demo`
* Name → `etlstorage12345` (unique)
* Region → your region

👉 Create

---

## STEP 3 — Create Containers

Go to Storage → Containers

Create:

* `inputfiles`
* `outputfiles`

---

# 🟢 PART 2 — Upload Data Files

---

## STEP 4 — Create Files (on your system)

---

### sales1.csv

```csv
id,name,price,quantity
1,Laptop,800,2
2,Phone,500,1
```

---

### sales2.csv

```csv
id,name,price,quantity
3,Tablet,300,3
4,Watch,200,2
```

---

## STEP 5 — Upload

👉 Upload both files into:

👉 `inputfiles`

---

# 🟢 PART 3 — Create Azure Data Factory

---

## STEP 6 — Create ADF

* Name → `adf-etl-project`
* Resource Group → same

👉 Create

---

## STEP 7 — Launch Studio

👉 Click **Launch Studio**

---

# 🟢 PART 4 — Create Linked Service

---

## STEP 8

👉 Manage → Linked Services → + New

Select:

👉 Azure Blob Storage

---

Fill:

* Name → `LS_Storage`
* Select storage

👉 Test → OK

---

# 🟢 PART 5 — Create Pipeline

---

## STEP 9

👉 Author → + → Pipeline

Rename:

👉 `ETL_Pipeline`

---

# 🟢 PART 6 — Add Parameters (Dynamic Files)

---

## STEP 10

Click empty canvas → Parameters → + New

---

### Add:

* Name → `fileList`
* Type → Array

---

### Default:

```json
[
 "sales1.csv",
 "sales2.csv"
]
```

---

# 🟢 PART 7 — Add Data Flow

---

## STEP 11

👉 Drag **Data Flow**

Rename:

👉 `Transform_Data`

---

👉 Settings → + New → open Data Flow

---

# 🟢 PART 8 — Build Data Flow

---

# 🔹 STEP 12 — Add Source

👉 Add Source → New dataset

* Name → `DS_Sales`
* Container → `inputfiles`

---

## Add Parameter in Dataset

* Name → `fileName`

---

## File name:

```text
@dataset().fileName
```

---

# 🔹 STEP 13 — Use Parameter in Source

👉 Source → dataset parameter:

```text
@pipeline().parameters.fileList[0]
```

(temporary for testing)

---

---

# 🔹 STEP 14 — Convert Data Type

👉 Add **Derived Column**

---

Add:

```text
price = toInteger(price)
quantity = toInteger(quantity)
```

---

# 🔹 STEP 15 — Add New Column

👉 Add another Derived Column

---

```text
total = price * quantity
```

---

---

# 🔹 STEP 16 — Aggregate (TOTAL SALES)

---

👉 Add **Aggregate**

---

Group by:

* name

---

Add:

```text
total_sales = sum(total)
```

---

---

# 🔹 STEP 17 — Add Sink

---

👉 Add Sink → New dataset

* Name → `DS_Output`
* Container → `outputfiles`

---

---

# 🔹 STEP 18 — Fix Output File

---

👉 Optimize → Single partition

👉 Settings:

```text
sales_summary.csv
```

---

---

# 🟢 PART 9 — Add ForEach (Multiple Files)

---

## STEP 19

👉 Go back to pipeline

👉 Add **ForEach**

---

### Items:

```text
@pipeline().parameters.fileList
```

---

---

## STEP 20 — Move Data Flow inside loop

---

👉 Inside ForEach → add Data Flow

---

## STEP 21 — Pass Parameter

---

```text
fileName = @item()
```

---

---

# 🟢 PART 10 — Add Trigger (Automation)

---

## STEP 22

👉 Add Trigger → New

---

### Choose:

👉 Schedule Trigger

---

Set:

* Daily
* Time → any

---

👉 Activate

---

---

# 🟢 PART 11 — Run Pipeline

---

## STEP 23

👉 Click:

✔ Save All
✔ Publish All

---

👉 Start Debug Session

---

👉 Click Debug

---

---

# 🟢 PART 12 — Monitor

---

## STEP 24

👉 Monitor tab

Check:

✔ Pipeline run
✔ Status

---

---

# 🟢 PART 13 — Check Output

---

## STEP 25

👉 Go to Storage → outputfiles

👉 Open:

👉 `sales_summary.csv`

---

# 🎉 FINAL OUTPUT

```csv
name,total_sales
Laptop,1600
Phone,500
Tablet,900
Watch,400
```

---

# 🧠 WHAT YOU BUILT

---

✔ End-to-end ETL pipeline
✔ Multi-file processing
✔ Data transformation
✔ Aggregation
✔ Automation (trigger)
✔ Monitoring

---

# 🏆 THIS IS INDUSTRY LEVEL

You can now say:

👉 “I built a complete ETL pipeline using Azure Data Factory with dynamic processing and transformations.”

---

# 🚀 NEXT STEP (VERY IMPORTANT)

Now you are ready for:

✔ Interview Questions
✔ Resume Project Description
✔ Advanced (API / Incremental Load)

---

👉 Tell me:

**“Interview Questions”** or **“Resume Project”** 👍
