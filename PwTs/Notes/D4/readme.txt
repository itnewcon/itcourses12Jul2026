Objects, Interfaces & Type Aliases

Till now we worked with simple variables and arrays
Today we move to real-world data structures - objects and models

In automation frameworks
    "Users -> Objects"
    "Login Data -> Objects"
    "API Response -> Objects"

STEP 1: Create File
    day4.ts

    Basic Object
        let user : { name: string; age: number } = {
            name: "John",
            age:30
        };

        console.log(user.name);  // John
        console.log(user.age);   // 30     

        TS ensures object structure is correct

    Interfaces
        interface User{
            name: string;
            age: number;
            isAdmin: boolean;
        }

        let u1: User ={
            name: "Admin",
            age:38,
            isAdmin:true
        }

        let u2: User ={
            name: "Employee",
            age:28,
            isAdmin:false
        }

        Console.log("Loggin in: ",u1.name);   // Admin



Use in Function

        interface User{
            name: string;
            age: number;
            isAdmin: boolean;
        }

        let u1: User ={
            name: "Admin",
            age:38,
            isAdmin:true
        }

        let u2: User ={
            name: "Employee",
            age:28,
            isAdmin:false
        }

    function login(data: User): void
    {
      Console.log("Loggin in: ",data.name);   // Admin  // Employee
    }


    function validate(data: User): boolean
    {
        return data.isAdmin;
    }


    function getAge(data: User): number
    {
        return data.age;
    }

    login(u1)
    login(u2)

    console.log("User U1 is Admin: ", validate(u1) );
    console.log("User U2 is Admin: ", validate(u2) );

    console.log("User U1's Age: ", getAge(u1) );
    console.log("User U2's Age: ", getAge(u2) );




Nested Objects

    interface Address {
        city: string;
        pincode: number;
    }

    interface Employee {
        name: string;
        address: Address;
    }

    let emp: Employee = {
        name: "Menuka",
        address:{
            city:"Aus",
            pincode:332211
        }

    };

    console.log("City:", emp.address?.city);  // if address exist then get city.

Run: npx ts-node day4.ts




Example:

    interface Address {
        city: string;
        state: string;
        country: string;
        pincode: number;
    }

    // User Profile Interface
    interface UserProfile {
        readonly id: number;          // Cannot be changed
        name: string;
        email: string;
        isActive: boolean;
        address?: Address;            // Optional property
    }

    // User Profile Object
    const user: UserProfile = {
        id: 101,
        name: "Vishal",
        email: "vishal@test.com",
        isActive: true,
        address: {
            city: "Pune",
            state: "Maharashtra",
            country: "India",
            pincode: 411001
        }
    };



    function printUserDetails(user: UserProfile): void {
        console.log("User ID:", user.id);
        console.log("Name:", user.name);
        console.log("Email:", user.email);

        // Optional chaining
        console.log("City:", user.address?.city);
    }

    printUserDetails(user);
