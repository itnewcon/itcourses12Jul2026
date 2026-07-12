File Handling

Learn how to store data permanently by reading from and writing to text 
and CSV files, enabling Python applications to manage real-world data.


Understand file handling concepts.
Create, read, write, and append text files.
Use the with statement for file operations.
Read and write CSV files.
Process records stored in CSV format.



Until now, all our programs stored data in variables.
        For example:

        name = "Rahul"

When the program ends, the data is lost.
The data must be saved permanently.
Python provides File Handling to store information in files so that it can be used even after the program closes


What is File Handling?
    File handling allows programs to:
        Create files
        Read files
        Write files
        Update files
        Delete files

1. Text Files
    Examples:
        notes.txt
        students.txt
        employees.txt

2. CSV Files
    CSV = Comma Separated Values

Example:
    ID,Name,Salary
    101,Rahul,50000
    102,Priya,60000

    Used in:

        Excel
        Databases
        Reports
        Opening Files

Syntax
    file = open("filename.txt", "mode")




File Modes
    Mode	Description
    r	    Read
    w	    Write (Overwrite)
    a	    Append
    x	    Create New File
    r+	    Read and Write    


Example 1:
    file = open("abc.txt","w")
    file.write("abcd")
    file.close()


    file = open("abc.txt","r")
    content = file.read()
    print(content)
    file.close()


Example 2 :
    file = open("notes.txt", "a")
    file.write("\nLearning File Handling")
    file.close()

    file = open("notes.txt","r")
    content = file.read()
    print(content)
    file.close()


Recommended approach.

    with open("notes.txt", "r") as file:
        print(file.read())

    Advantages:

        Automatically closes the file.
        Cleaner code.
        Professional practice.




    with open("notes.txt", "r") as file:
        for line in file:
            print(line.strip())




    with open("notes.txt", "r") as file:
        lines = file.readlines()
    
    print(lines)


Writing CSV
    import csv
    with open("employees.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Salary"])
        writer.writerow([101, "Rahul", 50000])
        writer.writerow([102, "Priya", 60000])



Reading CSV
    import csv

    with open("employees.csv", "r") as file:
        reader = csv.reader(file)
        for r in reader:
            print(r)




Hands-On 1: Notes Application
Problem Statement

Create a simple Notes Application.

The application should allow the user to:

Add a new note.
View all notes.
Exit the application.

Store notes in a text file named notes.txt.

Sample Output
1. Add Note

2. View Notes

3. Exit

Enter Choice: 1

Enter Note:
Learn Python Functions

Note Saved Successfully
Solution
while True:

    print("\n===== Notes Application =====")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        note = input("Enter Note: ")

        with open("notes.txt", "a") as file:
            file.write(note + "\n")

        print("Note Saved Successfully.")

    elif choice == "2":

        try:
            with open("notes.txt", "r") as file:

                print("\nYour Notes:\n")

                print(file.read())

        except FileNotFoundError:

            print("No notes available.")

    elif choice == "3":

        print("Exiting Notes Application.")
        break

    else:

        print("Invalid Choice.")
