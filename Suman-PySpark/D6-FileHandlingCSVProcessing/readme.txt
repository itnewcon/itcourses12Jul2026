File Handling, CSV Processing and Exceptional Handling

Learning Goal,
    Read data from files
    Write data into files
    Work with CSV files
    Handle runtime errors using exception handling
    Process real-world structured data files
    Build small data processing pipelines similar to ETL systems in PySpark


we learned:
    ✔ Lists
    ✔ Tuples
    ✔ Sets
    ✔ Dictionaries
    ✔ Collection Operations
    ✔ Student & Employee Data Models

Today we move closer to real-world data engineering: working with files and datasets.

Part 1 — What is File Handling?
    File handling allows us to:
        Store data permanently
        Read existing data
        Write new data
        Process real datasets

    In Data Engineering, most data comes from files like:
        CSV
        JSON
        Logs
        Text files


File Modes in Python
    Mode	Meaning
    r	    Read
    w	    Write (overwrite)
    a	    Append
    x	    Create new file

Part 2 — Writing Files
    Used to store data into a file.

    Example 1 - Write File
        file = open("data.txt","w")
        file.write("Welcome to PySpark Training")
        file.close()

    A file named data.txt is created with text inside.


Hands-On 1
    Create file:
        write_demo.py

    Code:
        file = open("employee.txt", "w")
        file.write("ID: 101, Name: Rahul, Dept: IT")
        file.close()


Part 3 — Reading Files

    Used to read data from a file.

    file = open("employee.txt", "r")
    data = file.read()
    print(data)
    file.close()

    Output
        ID: 101, Name: Rahul, Dept: IT

    Reading Line by Line
        file = open("employee.txt", "r")
        for line in file:
            print(line)

        file.close()



    Hands-On 2

        Create file:

            read_demo.py

        Code:

            file = open("employee.txt", "r")

            for line in file:
                print(line.strip())

            file.close()        

Part 4 — CSV Files
    CSV = Comma Separated Values  
    Example:
        id,name,salary
        101,Rahul,50000
        102,Amit,60000          

    Why CSV is Important?
        CSV is widely used in:
            Data Engineering
            Databases
            ETL pipelines
            PySpark datasets



    Reading CSV File
        
        import csv
        with open("emp.csv","r") as file:
            reader = csv.reader(file)

            for row in reader:
                print(row)


    Writing CSV File
        import csv

        data = [
            ["id", "name", "salary"],
            [101, "Rahul", 50000],
            [102, "Amit", 60000]
        ]

        with open("output.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(data)

Hands-On 3 — Employee CSV Processing
    Goal:
        Read employee data and calculate total salary.

    Step 1 — Create CSV File

    employees.csv
        id,name,salary
        101,Rahul,50000
        102,Amit,60000
        103,Neha,70000

    Step 2 — Code
        import csv

        total_salary = 0
        with open("employees.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:

                total_salary += int(row["salary"])

        print("Total Salary:", total_salary)

    Output

        Total Salary: 180000

    Real Industry Use
        This is exactly how PySpark reads datasets before processing.