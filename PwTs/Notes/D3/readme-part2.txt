Default Parameters - If no value is passed, default is used
    function login(username: string, role: string = "user" ): string{
        return `${username} logged in as ${role}`;
    }

    console.log(login("Admin"))
    console.log(login("Admin","SuperAdmin"))



Arrow Functions 
    Normal Function:
        function multiply(a: number, b: number): number {
            return a * b;
        }

    Arrow Function:
        const multiplyArrow = (a: number, b: number): number =>{
            return a * b;
        }

        console.log(multiplyArrow(10,20));

    Short Arrow Version:
        const square = (num: number): number => num * num;

            OR

        const squareArrow = (a: number): number =>{
            return a * a;
        }

        console.log(square(10));


Typed Arrays:
    Number Arrays
        let numbers: number[] = [10, 20, 30, 40];

    String Array
        let users: string[] = ["Admin", "Tester", "Manager"];

        let marks: Array<number> = [ 60, 70, 80 ]

Array Utilities
    filter() - Used to filter data
        let scores: number[] = [45, 60, 75, 30, 90];

        let passed = scores.filter(score => score >= 50 )
        console.log("Passed Students:",passed)

    map() - Used to transform data

        let prices: number[] = [ 100, 200, 300 ];
        let discounted = prices.map( price => price * 0.9 );
        console.log("Discounted Prices: ", discounted);

    reduce()
        Used to combine values               x
            let cart: number[] = [100, 200, 300];

                sum = 0
                sum = sum + item
                300 =  100 + 200
                600 =  300 + 300
            let total = cart.reduce( (sum, item) => sum + item  , 0 )
            console.log("Total cart value: ", total);

    // npx ts-node src\index.ts