Python Basics for Automation Testing

Learning Goals
    Understand Python syntax used in automation
    Write Python logic
    Understand functions and conditions


Part 1- Why python knowledge is required
    Automation is logic written in a programming language.

    Playwright is the tool, core library, framework.
    python is the language that tells the tool what to do.


Part 2 - Python environment
    venv ? “It means Python virtual environment is active
    venv\Scripts\activate

Part 3 : Python Basics Used in Automation
    Variable means storing data in memory

        day2_basics.py
            username="admin"
            password="admin123"
            age=30
            is_logged_in = False    

            print(username)
            print(password)
            print(age)
            print(is_logged_in)

            Python does not need data type declaration

    Conditions (if–else)
        Automation testing is full of decisions.

        entered_username = "admin"
        entered_password = "admin123"

        if entered_username == "admin" and entered_password == "admin123":
            print("Login Successful")
        else:
            print("Login Failed")

    Loops (for loop)
        Automation often repeats actions

        urls = ["https://google.com", "https://example.com"]

        for url in urls:
            print("Opening: ", url)

        Tomorrow, same loop will open websites automatically

    Functions (VERY IMPORTANT)
        Functions avoid code repetition.
        Automation frameworks are built using functions.

        def login(username, password):
            if username == "admin" and passwrod == "admin123":
                print("Login Successful")
            else:
                print("Login Failed")    

        login("admin","admin123")
        login("user","pass")   
        login("admin","admin")             

        Playwright scripts are nothing but functions calling browser actions.

def welcome():
    print("Hello")
    print("Bye")

welcome()
welcome()


def addition():
    print(10+20)
    print(5+2)

addition()
addition()

Part 4: Python + Playwright Connection
    def test_open_website():
        pass

    This is a Python function.
    Inside this function, we call Playwright commands
            

    def open_site(url):
        print("Opening website:", url)

    open_site("https://google.com")

    Tomorrow, instead of print, Playwright will open browser


Part 5: Automation Logic
    websites = ["Google", "Amazon", "Flipkart"]  

    for site in websites:
        print(site, "tested successfully")  

    Mistake	                Fix
    Indentation error	    Use 4 spaces
    Missing colon	        Add :
    Wrong variable name	    Case sensitive


Assignment 1:
    Create function open_website(name) and print:
    Opening website: Google  

Assignment 2:
    Create list of 3 usernames.
    Loop and print each username.

Assignment 3:
    Write login validation using if-else.

Assignment 4 (Advanced):
    Call login function with correct & incorrect values.




def add(x,y):
    return x+y


def sub(x,y):
    return x-y


a = int( input("Enter number1: "))
b = int( input("Enter number2: "))

ans = add(a,b)    
print("Addition is ",ans)    

ans = sub(a,b)    
print("Subtraction is ",ans)    


