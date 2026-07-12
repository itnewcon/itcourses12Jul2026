Slicers and Filters

    So far, we have learned how to:
        Import data
        Clean and transform data
        Build relationships
        Create DAX measures
        Create charts
        Build tables and matrix reports
        Create KPI Cards and Gauge Charts

Today, we are going to make our reports interactive.



Show only West Region sales.
Show only 2024 data.
Show only Furniture products.
Apply the same filter to every page.


Instead of creating multiple reports, we can use Slicers and Filters.

you'll be able to build interactive dashboards where users can filter data with just a few clicks

Learning Objectives
    Understand Filters and Slicers
    Explain Visual Filters
    Explain Page Filters
    Explain Report Filters
    Create Region and Date slicers
    Sync slicers across report pages
    Build interactive dashboards

What is a Filter?

    A Filter limits the data shown in a report.

    Example:

    Without filter:

        Region	Sales
        East	100000
        West	45000
        South	42000
        North	40000

    Apply filter:
        Region = East

    Now only East data appears.

What is a Slicer?
    A Slicer is a visual that allows users to filter reports interactively.

    Example:

        Region
            ☐ East
            ☐ West
            ☐ North
            ☐ South

    When a user clicks West, all connected visuals update automatically.

Difference Between Filters and Slicers
Feature	                    Filter                  Slicer
Visible to report users	    Usually hidden	        Visible
User interaction	        Limited	                Easy
Dashboard friendly	        No	                    Yes
Interactive	                No	                    Yes

Types of Filters
There are three main filter levels in Power BI.

1. Visual Filters
    Affect only one visual.

    Example:
    A Column Chart shows only Technology sales, 
    while other visuals continue showing all categories.

2. Page Filters
    Affect every visual on the current page.
    Example:
    Every chart on Page 1 shows only East region data.

3. Report Filters
    Affect every page in the report.
    Example:
    Every page shows only 2024 data.


STEP 1: Create Excel Dataset

Open Excel.

Create:

OrderDate	Region	Category	Product	Sales	Profit

Copy:

OrderDate,Region,Category,Product,Sales,Profit
2024-01-05,West,Furniture,Chair,12000,2000
2024-01-10,East,Technology,Laptop,45000,8000
2024-01-12,South,Office Supplies,Pen,2000,500
2024-02-01,North,Furniture,Table,15000,3000
2024-02-05,West,Technology,Mobile,30000,6000
2024-02-10,East,Office Supplies,Notebook,5000,1200
2024-03-01,South,Furniture,Sofa,40000,9000
2024-03-05,North,Technology,Tablet,25000,5000
2024-03-10,West,Office Supplies,Marker,3000,700
2024-03-15,East,Furniture,Bed,50000,10000




STEP 2: Save the File

Save as:

Day24_Slicers_Filters.xlsx
STEP 3: Import into Power BI
Open Power BI Desktop.
Click Home → Get Data → Excel Workbook.
Select Day24_Slicers_Filters.xlsx.
Click Load.
HANDS-ON 1: Add Region Slicer
Goal

Allow users to filter the report by Region.

STEP 1

Click a blank area on the report canvas.

STEP 2

In the Visualizations pane, click the Slicer visual.

The icon looks like a small rectangle with a funnel.

A blank slicer appears.

STEP 3

From the Fields pane, drag:

Region

to the slicer's Field area.

Expected Result

The slicer displays:

Region

☐ East
☐ North
☐ South
☐ West
STEP 4

Click:

West
Observe

Every visual on the page now shows only West Region data.

STEP 5

Hold Ctrl (optional if multi-select is enabled) and select:

West
East

Now the report displays data for both regions.








HANDS-ON 4: Apply a Page Filter
    Goal
    Filter every visual on the current page.

    STEP 1

    Locate:

    Filters on this page
    STEP 2

    Drag:

    Region

    into the Page Filters area.

    STEP 3

    Select:

    East
    Observe

    Every visual on the current page now displays only East Region data.




Apply a Report Filter
Goal

Filter every page in the report.

STEP 1

Locate:

Filters on all pages
STEP 2

Drag:

Category

into this area.

STEP 3

Select:

Furniture
Observe

Navigate to another report page.

Furniture remains selected because the Report Filter affects every page.