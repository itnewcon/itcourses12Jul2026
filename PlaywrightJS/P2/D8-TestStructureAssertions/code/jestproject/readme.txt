Create Project
    mkdir reverse-string-tests
    cd reverse-string-tests
    npm init -y

reverse-string-tests/
│
|    src
|     │   reverseString.js
│
├── __tests__/        (for Jest)
│   └── reverseString.test.js
│
├── test/             (for Mocha)
│   └── reverseString.test.js
│
├── package.json


    Install jest
        npm install --save-dev jest

    Update package.json
        "scripts": {
        "test": "jest"
    }


    Create Test File
        __tests__/reverseString.test.js

        const reverseString = require('../src/reverseString');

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

    Run Tests:
        npm test
    
