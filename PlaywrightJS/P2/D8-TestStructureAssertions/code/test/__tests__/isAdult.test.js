const isAdult = require('../isAdult');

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
