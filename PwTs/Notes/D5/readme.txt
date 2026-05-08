OOP in TS

    Till now we created data models using interfaces and objects
    Today we move to OOP - Object Oriented Programming

    Page Objects -> Classes
    Base Test -> Abstract Classes
    Reusable Actions -> Inheritance

Create File
    day5.ts

    Classes and Constructors
        Classes are blueprint for the house
        Objects are real entity or the real house

        class User
        {
            name: string;

            constructor(x: string)
            {
                this.name = x;
            }

            display(){
                console.log("Hello "+this.name);
            }
        }

        const u1 = new User("Menica");   [  u1 -> name = Menica ]
        u1.display();

        const u2 = new User("Radha");    [  u2 -> name = Radha ]
        u2.display(); 

    
        Class = Blueprint
        Constructor = Runs when object is created
        this = Current object


Access Modifiers
    public (Default)
       Accessible everywhere.         

    private
        Accessible only inside class.

    protected
        Accessible in class + child classes.
    

    class Account
    {
        public name: string;
        private balance: number;

        consturctor(name: string, balance: number)
        {
            this.name = name;
            this.balance = balance;
        }

        showBalance()
        {
            console.log(this.balance);
        }

    }    

    const u1 = new Account("Menica",50000);   [  u1 -> name = Menica ]
    u1.showBalance();



Inheritance
    Parent Class
        class Animal
        {
            speak()
            {
                console.log("Animal makes sound");
            }
        }

    
    Child Class
        class Dog extends Animal
        {
            bark()
            {
                console.log("Dog barks");
            }
        }

    
        const d = new Dog();
        d.speak();
        d.bark();


Run: npx ts-node day5.ts        


Abstract Class
    Can not create object directly
    Must be extended


    abstract class BaseTest{
        abstract login(): void;

        startTest(){
            console.log("Starting Test...")
        }
    }

    class A extends BaseTest{
        login()
        {
            console.log("I am from base class abstract...")
        }
        start()
        {
            console.log("Starting Child Test...")
        }
    }

    const ob1 = new A();
    ob1.startTest()
    ob1.start()


Why use OOP in automation?
Difference between abstract class and interface?
Why private fields?
Why inheritance?

Classes create page objects, abstract classes create base frameworks, and inheritance helps reuse code.
