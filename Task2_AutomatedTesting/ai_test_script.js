// ai_test_script.js
// Example Selenium WebDriverJS test (Node) AI-assisted style.
// Run: npm install selenium-webdriver


const { Builder, By, until } = require('selenium-webdriver');


(async function loginTests() {
let driver = await new Builder().forBrowser('chrome').build();
try {
// Valid login
await driver.get('https://example.com/login');
await driver.findElement(By.id('username')).sendKeys('testuser');
await driver.findElement(By.id('password')).sendKeys('correctpassword');
await driver.findElement(By.id('login-button')).click();
await driver.wait(until.elementLocated(By.css('.welcome')), 5000);
console.log('Valid login: PASSED');


// Invalid login
await driver.get('https://example.com/login');
await driver.findElement(By.id('username')).sendKeys('wronguser');
await driver.findElement(By.id('password')).sendKeys('badpass');
await driver.findElement(By.id('login-button')).click();
await driver.wait(until.elementLocated(By.css('.error')), 5000);
console.log('Invalid login: PASSED');
} catch (err) {
console.error('Test error', err);
} finally {
await driver.quit();
}
})();