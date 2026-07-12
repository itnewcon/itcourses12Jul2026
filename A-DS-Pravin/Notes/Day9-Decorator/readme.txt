What is a Decorator?
    it is a functon that adds extra behavior to another function without changing the 
    original function code

    Coffee
    Add Sugar
    Add Cream

    Decorators Sugar, Cream adds extra features

Original Function
       ↓
Decorator wraps it
       ↓
New Enhanced Function


Why Decorators?

    Without decorators:

        def login():
            print("Login successful")


    before every function you want:
        Starting...
        Ending...



Basic Wrapper Decorator
    def decorator_function(original_function):
        def wrapper():
            print("Before function")
            original_function()
            print("After function")
        
        return wrapper


def hello():
    print("Hello")


hello = decorator_function(hello)



Complete:
def decorator_function(original_function):

    def wrapper():
        print("Before function")

        original_function()

        print("After function")

    return wrapper


@decorator_function
def hello():
    print("Hello")


hello()


Decorators with Arguments
def decorator_function(original_function):

    def wrapper(*args, **kwargs):

        print("Before function")
        # *args,  (10, 20, 30)
        # **kwargs, {"name":"Yuvan"}
        original_function(*args, **kwargs)

        print("After function")

    return wrapper


@decorator_function
def greet(name):
    print("Hello", name)


greet("Yuvan")



Closure Scope in Decorators

    Decorator remembers:

    original_function

    even after outer function finished.



inner() remembers msg
    That is closure.

def outer(msg):

    def inner():
        print(msg)

    return inner


x = outer("Hello")

x()






nonlocal in Decorators
    used when modifying outer vairble

def counter_decorator(func):

    count = 0

     def wrapper():

        nonlocal count

        count += 1

        print("Called", count, "times")

        func()

    return wrapper

@counter_decorator
def hello():
    print("Hello")


hello()
hello()
hello()    

Called 1 times
Hello

Called 2 times
Hello

Called 3 times
Hello


Why nonlocal Needed?

Without it:

    count += 1

creates new local variable.

Error occurs.




Decorator Function
       ↓
Creates Wrapper
       ↓
Wrapper remembers original function
       ↓
Adds extra behavior
       ↓
Returns wrapper


Closures that wrap functions