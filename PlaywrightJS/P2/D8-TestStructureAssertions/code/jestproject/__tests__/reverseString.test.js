const reverseString = require('../reverseString');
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
