const fizzBuzz = require('../fizzBuzz');
const {expect} = require('chai');

 describe('FizzBuzz Tests', ()=>{
            
            it('should return Fizz', ()=>{
                expect(fizzBuzz(6)).to.equal("Fizz");
            });

            it('should return FizzBuzz', ()=>{
                expect(fizzBuzz(15)).to.equal("FizzBuzz");
            });


            it('should return Buzz', ()=>{
                expect(fizzBuzz(10)).to.equal("Buzz");
            });


            it('should return 7', ()=>{
                expect(fizzBuzz(7)).to.equal(7);
            });

});