BDD (Behavior Driven Development)
    Concept
    Project Setup
    Folder Structure
    Complete Example
    Run

What is BDD
    BDD = writing tests in plain english

    Feature: Google Search
        Given user opens browser
        When user navigates to Google
        Then page title should contain Google

    Non-technical people can also understand this.


Step 1 - Create Project Folder
        bdd-sel-project

Step 2 - Create Venv
        python -m venv venv
        ./venv/Scripts/activate

Step 3 - Install Required Libraries
        pip install selenium behave webdriver-manager

    
Step 4 - Project Structure
    bdd-selenium-project/
    │
    ├── features/
    │   ├── google.feature
    │   ├── steps/
    │   │   └── google_steps.py
    │   └── environment.py
    │
    ├── requirements.txt


Step 5 - Write Feature File (Gherkin)
    features/google.feature

    Feature: Google Test
        Scenario: Open Google page
            Given user launches browser
            When user opens google website
            Then user should see google in title


    Step Definition
        features/steps/google_steps.py

            from behave import given, when, then
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager

            @given('user launches browser')
            def step_launch_browser(context):
                context.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

            @when('user opens google website')
            def step_open_google(context):
                context.driver.get("https://www.google.com")
            
            @then('user should see google in title')
            def step_verify_title(context):
                assert "Google" in context.driver.title
                context.driver.quit()


    7. environment file
        features/environment.py

        def before_scenario(context,scenario):
            print("Starting scenario:",scenario.name)

        def after_scenario(context, scenario):
            print("Ending scenario:",scenario.name)

    
    8. Run
        behave

        Output
        Feature: Google Test

        Scenario: Open Google page
            Given user launches browser ✔
            When user opens google website ✔
            Then user should see google in title ✔
            

    9. Generate requirements.txt
        pip freeze > requirements.txt

    10. Git

    11. Real Understanding
        BDD Part	    Meaning
        Feature	        What to test
        Scenario	    Test case
        Given	        Precondition
        When	    Action
        Then	    Verification

    12. Flow

    Feature file (English)
            ↓
    Step definitions (Python)
            ↓
    Selenium executes browser
            ↓
    Result shown