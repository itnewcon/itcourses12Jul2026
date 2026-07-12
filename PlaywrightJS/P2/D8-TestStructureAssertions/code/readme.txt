Test Structure and Assertions
    we explored the basics of unit testing in JavaScript using Jest and Mocha.
    
    writing structured, readable tests, using assertions the right way 
    and organizing test files in a scalable way.

    src/ [ developers fodler ]
    tests/ [ your workspace ]

Part 1 - Writing Test Cases
    What is a test case?
        A test case is a single check to confirm that a function or 
        feature behaves as expected.

    Good Test Case Checklist:
        Descriptive name    test('',  )
        Clear expected outcome
        Covers one scenario
        Uses setup/teardown if needed


    function isAdult(age)
    {
        return age >= 18;
    }

    test('return true when age is 18 or older', ()=>{
        expect(isAdult(18)).toBe(true);
        expect(isAdult(21)).toBe(true);
    })

    test('should return false for age below 18',()=>{
        expect(isAdult(17)).toBe(false);
    })




    Practical - JEST PROJECT
        Create Project - project

        In Terminal
           Run: npm init -y
           Run: npm install --save-dev jest

        Update package.json
            "scripts": {
                "test": "jest"
            }
        Create Function
            isAdult.js
                function isAdult(age) {
                    return age >= 18;
                }

                module.exports = isAdult;

        Create Test File
            __tests__/isAdult.test.js
                const isAdult = require('../src/isAdult');

                describe('isAdult function', () => {

                    test('should return true when age is 18 or older', () => {
                        expect(isAdult(18)).toBe(true);
                        expect(isAdult(21)).toBe(true);
                    });

                    test('should return false when age is below 18', () => {
                        expect(isAdult(17)).toBe(false);
                        expect(isAdult(10)).toBe(false);
                    });

                });


        Run Jest
            npm test






    Assertions
        What is an Assertion?
            An assertion is a statement that checks if your code's output matches 
            the expected result.
            
            toBe(value)
                Checks strict equality (===)
            
            toEqual(object)
                Deep equality (arrays, objects)

            toBeNull()
                Checks if value is null

            toBeDefined()
                Checks if variable is defined

            toContain(value)
                Checks if item is in array/string
                expect([1,2,3]).toContain(2);

            toThrow()
                Checks if function throws an error
                expect(()=> divide(1,0)).toThrow();

Part 3 - Assertions in Mocha + Chai
    Chai styles:
        expect()
            expect(isAdult(18)).to.be.true;
            expect([1,2,3]).to.include(2);
            expect(()=>divide(1,0)).to.throw();

        assert()

        Use one assertion per test where possible.
        This keeps failure clear and specific.


    Organizing test files and structure

        project/
        │
        ├── src/
        │   ├── utils.js
        │
        ├── test/ (for Mocha)
        │   ├── utils.test.js
        │
        ├── __tests__/ (for Jest)
        │   ├── utils.test.js

    Naming Conventions
        utils.test.js or utils.spec.js
        Place test files next to code or in separate test/ folder
        Match file names (math.js → math.test.js)


    Test Suites & Grouping
        In Jest or Mocha, you can group tests using describe():
            describe('', ()=>{

                it('should return true for age 18+'',()=>{
                    expect(isAdult(20)).toBe(true);

                });

                it('should return false for age < 18'',()=>{
                    expect(isAdult(16)).toBe(false);
                });

            });

        This improves readability and test output structure.

Part 4 - Hands On Practical
    Write and organize test cases with assertions

    1] Create: reverseString.js
        function reverseString(str) {
            // "sakshi".split('')  => s a k s h i  .reverse() => i h s k a s .join() => "ihskas"
            return str.split('').reverse().join('');
        }
        module.exports = reverseString;

    2] Create a test file inside test\ : reverseString.test.js
    Write a describe() block for the function
    Add at least 3 test cases:
        Reversing a normal string → "hello" → "olleh"
        Reversing a single letter → "a" → "a"
        Reversing empty string "" => ""

    Create a project folder reverse-string-tests
    cd reverse-string-tests 

    Run: npm init -y

    install dependencies
        jest ?
            npm install --save-dev jest  [ ONLY IF JEST ]

            OR

        mocha and chai ?
            Run: npm install --save-dev mocha chai

    Create the function file
        reverseString.js
            function reverseString(str) {
                return str.split('').reverse().join('');
            }

            module.exports = reverseString;


    Create the Test File
        reverseString.test.js
            Jest ?  __tests__/reverseString.test.js
                const reverseString = require('./reverseString');
                describe('reverseString function', () => {

                    test('reverses a normal string', () => {
                        expect(reverseString('hello')).toBe('olleh');
                    });

                    test('reverses a single letter', () => {
                        expect(reverseString('a')).toBe('a');
                    });

                    test('reverses an empty string', () => {
                        expect(reverseString('')).toBe('');
                    });

                });

            Mocha + Chai Version ? test/reverseString.test.js
                const { expect } = require('chai');
                const reverseString = require('./reverseString');

                describe('reverseString function', () => {
                    it('should reverse a normal string', () => {
                        expect(reverseString('hello')).to.equal('olleh');
                    });

                    it('should return the same single letter', () => {
                        expect(reverseString('a')).to.equal('a');
                    });

                    it('should return an empty string when input is empty', () => {
                        expect(reverseString('')).to.equal('');
                    });
                });


        package.json
            Jest ?
                "scripts":{
                    "test":"jest"
                }

            Mocha ?
                "scripts":{
                    "test":"mocha"
                }

        Run the tests
            npm test

        You should see output confirming that all 3 test cases passed.

