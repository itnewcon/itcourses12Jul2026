What are closures ?
    A closure happens when:
        A function is created inside another function
        The inner function remembers variables from the outer function
        Even after the outer function finishes execution

        def outer():
            message = "Hello"

            def inner():
                print(message)

                return inner

        result = outer()
        result()    

    inner() is inside outer()
    message belongs to outer()
    Even after outer() finishes, inner() remembers message

    That memory behavior is called a closure.        




2. Inner Functions

    Functions created inside another function are called inner functions.

    Example
        def parent():

            def child():
                print("I am child function")

            child()

        parent()


3. Variable Scope

    Scope means:

    Where a variable can be accessed

    Scope	Meaning
    Local	Inside function
    Global	Outside all functions

    Local Variable

        Created inside function.

        def test():
            x = 10
            print(x)

        test()

    Global Variable
        Created outside function.
        x = 100

        def test():
            print(x)

        test()

        Output
            100

        Global variables can be accessed everywhere.

    
    Using global Keyword
        x = 10

        def test():
            global x
            x = x + 1
            print(x)

        test()


    nonlocal Keyword

        nonlocal is used inside nested functions.

        It modifies variable from outer function.

        Example
            def outer():
                count = 0

                def inner():
                    nonlocal count
                    count += 1
                    print(count)

                inner()
                inner()

            outer()
        Output
        1
        2



    Why nonlocal Needed?

        Without nonlocal, Python creates new local variable.

        def outer():
            count = 0

            def inner():
                count += 1

            inner()

        outer()
        
        Error
        UnboundLocalError



    Closure Use Cases

        Closures are used for:
            Use Case	        Example
            Data hiding	        Private counters
            State storage	    Remember values
            Function factories	Create customized functions
            Decorators	        Wrapper functions
            Callbacks	        Event handling


    Hands-on 1 – Simple Closure Function
        def greeting(name):
            def message():
                print("Hello", name)

            return message

        obj = greeting("Yuvan")
        obj()
        Output
            Hello Yuvan

    Hands-on 2 – Counter Using Closure
