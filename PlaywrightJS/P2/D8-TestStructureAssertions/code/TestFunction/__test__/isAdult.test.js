const isAdult = require('../isAdult');

test('should return true when age is 18 or older', () => {
        expect(isAdult(18)).toBe(true);
        expect(isAdult(21)).toBe(true);
});