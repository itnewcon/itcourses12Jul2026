File Handling in Python

Files
    Without files:
    D   ata disappears after program ends.

    With files:
        Data can be saved permanently.

    This is how:
        Logs are stored
        Reports are generated
        Applications save user data

    Understand file handling
    Read data from files
    Write data into files
    Learn file modes (r, w, a)
    Build simple logging programs


What is File Handling?
    Read files
    Write files
    Append data
    Store information permanently


Real-World Examples
    Saving reports
    Writing logs
    Reading configuration files
    Storing user details



Open a File
    file = Open("filename.txt","mode")



File Modes
    Mode	Meaning
    r	    Read
    w	    Write
    a	    Append
    x	    Create new file


data.txt
    Hello Students
    Welcome to Python


myfile.py
    file = open("data.txt", "r")
    content = file.read()   # read() reads entire file
    print(content)
    file.close()   # close() closes file



Write Mode (w)
    Used to write data into file.
        file = open("notes.txt", "w")
        file.write("Python File Handling")
        file.close()

Append Mode (a)
    Adds new content without deleting old content.
        file = open("notes.txt", "a")
        file.write("\nWelcome Students")
        file.close()

Hands-On 1: Write Student Data
    Take input student name
    write name into the file    


Best Practice: Using with

No need to manually close file.

with open("data.txt", "r") as file:
    content = file.read()
    print(content)