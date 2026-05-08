Create Project
    mkdir reverse-string-tests
    cd reverse-string-tests
    npm init -y

    Install Mocha + Chai
        npm install --save-dev mocha chai
    
    Create test folder
        test/reverseString.test.js [ QA Work ]

            const { expect } = require('chai');
            const reverseString = require('../src/reverseString');

            describe('reverseString function', () => {

                it('should reverse a normal string', () => {
                    expect(reverseString('hello')).to.equal('olleh');
                });

                it('should return the same single letter', () => {
                    expect(reverseString('a')).to.equal('a');
                });

                it('should return empty string', () => {
                    expect(reverseString('')).to.equal('');
                });

            });


    Create src folder [ Developers Work ]
        reverseString.js
            function reverseString(str) {
                    return str.split('').reverse().join('');
                    // "vikas"->  "sakiv"
            }

            module.exports = reverseString;


    Run Tests
        npm test
            > mochaproject@1.0.0 test
            > mocha

            reverseString function
                ✔ should reverse a normal string
                ✔ should return the same single letter
                ✔ should return empty string

            3 passing (25ms)
                