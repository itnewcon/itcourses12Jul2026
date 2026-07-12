Intermediate Python
    LangChain`
    FastAPI
    AI Agents
    Async programming
    Streaming
    Memory optimization

functools.wraps

        def my_decorator(func):
            def wrapper():
                print("Before function")

                func()

                print("After function")

            retrun wrapper


        # decorator replaced original function reference
        # without functools.wraps, python loses original metadata

        @my_decorator
        def hello():
            print("Hello")

        print(hello.__name__)            


hello = my_decorator(hello)




functools.wraps

from functools import wraps

        def my_decorator(func):
            @wraps(func)
            def wrapper():
                print("Before function")

                func()

                print("After function")

            retrun wrapper


        # decorator replaced original function reference
        # without functools.wraps, python loses original metadata

        @my_decorator
        def hello():
            print("Hello")

        print(hello.__name__)   




Inner function remembers outer variables.

def outer():

    message = "Hello Yuvan"

    def inner():
        print(message)

    return inner


obj = outer()

obj()



Generators & Iterators
    Used everywhere in:
        AI streaming
        APIs
        LangChain
        Big data

    
First understand iterator
    numbers = [10,20,30]

    x = iter(numbers)

    print(next(x))
    print(next(x))


yield vs return
    Normal Function (return)
        def test():
            return 1
            return 2


    Only first return works.

    Function ends immediately.

Generator (yield)
    def test():
        yield 1
        yield 2
        yield 3


    x = test()

    print(next(x))
    print(next(x))
    print(next(x))

  
   1 2 3


MOST IMPORTANT DIFFERENCE
return	            yield
Ends function	    Pauses function
Returns once	    Returns many times
Memory heavy	    Memory efficient

Mental Model
    return → STOP

    yield → PAUSE


Lazy Evaluation
    What is Lazy?
        Data created only when needed.

    Example
    def numbers():
        for i in range(1000000):
            yield i

    Does NOT create all million numbers immediately.
        Creates:
            one at a time

PART 7 — Memory Efficient Data Handling
    Problem with List
        numbers = [i for i in range(1000000)]

        Stores ALL numbers in memory.

        Memory heavy        

Generator Version
    numbers = (i for i in range(1000000))

    Only creates values when needed.

    Memory efficient
 

Hands-On
    numbers = (i for i in range(5))

    print(next(numbers))
    print(next(numbers))

    Output
        0
        1



        