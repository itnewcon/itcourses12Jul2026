module.exports = [
  { username: 'admin', password: 'admin123', expected: 'success' },
  { username: 'admin', password: 'wrongpass', expected: 'fail' },
  { username: 'wronguser', password: 'admin123', expected: 'fail' },
];
