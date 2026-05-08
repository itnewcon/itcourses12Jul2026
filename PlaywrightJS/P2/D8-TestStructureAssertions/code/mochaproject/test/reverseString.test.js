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