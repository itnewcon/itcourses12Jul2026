What is WebDriver?
    “WebDriver is an interface provided by Selenium that allows us to control browsers programmatically.”

    WebDriver = Remote control of browser
    Java program gives commands
    Browser performs actions


Common Browser Commands
    | Command                | Purpose              |
    | ---------------------- | -------------------- |
    | `get()`                | Open URL             |
    | `close()`              | Close current tab    |
    | `quit()`               | Close entire browser |
    | `navigate().to()`      | Open URL             |
    | `navigate().back()`    | Go back              |
    | `navigate().forward()` | Go forward           |
    | `navigate().refresh()` | Refresh page         |
    | `getTitle()`           | Get page title       |
    | `getCurrentUrl()`      | Get URL              |


    If we open Amazon from Google and click back, what should happen?
        Browser goes back → navigate().back()

Practical 1: Open Google Website
    Problem Statement
        Write a Selenium program to:
            Launch Chrome browser
            Open Google homepage

        Explanation:
            ChromeDriver launches Chrome
            get() opens a website


        OpenGoogle.java
            import org.openqa.selenium.WebDriver;
            import org.openqa.selenium.chrome.ChromeDriver;

            public class OpenGoogle {
                public static void main(String[] args) {

                    WebDriver driver = new ChromeDriver();
                    driver.get("https://www.google.com");

                }
            }


Practical 2: Navigate Forward & Backward
    Problem Statement
        Write a Selenium program to:
            Open Google
            Navigate to Amazon
            Go back to Google
            Go forward to Amazon

        Explanation
            navigate().to() works like get()
            Browser history is controlled by Selenium

        NavigationExample.java
            import org.openqa.selenium.WebDriver;
            import org.openqa.selenium.chrome.ChromeDriver;

            public class NavigationExample {
                public static void main(String[] args) throws InterruptedException {

                    WebDriver driver = new ChromeDriver();

                    driver.get("https://www.google.com");
                    Thread.sleep(2000);

                    driver.navigate().to("https://amazon.com");
                    Thread.sleep(2000);

                    driver.navigate().back();  // back to google
                    Thread.sleep(2000);

                    driver.navigate().forward(); // to amazon
                    Thread.sleep(2000);

                }
            }


