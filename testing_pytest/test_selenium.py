import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# In Pytest, your test MUST be inside a function that starts with 'test_'
def test_verify_homepage():
    # 1. Configure Chrome to run invisibly (Headless)
    chrome_options = Options()
    chrome_options.add_argument("--headless") # No UI
    chrome_options.add_argument("--no-sandbox") # Bypasses OS security model (needed for Linux cloud)
    chrome_options.add_argument("--disable-dev-shm-usage") # Overcomes limited resources in the cloud
    
    # 2. Start the WebDriver with our special cloud options
    driver = webdriver.Chrome(options=chrome_options)
    
    # 3. Navigate and perform actions
    driver.get("https://the-internet.herokuapp.com/")
    
    # 4. The Pytest Assertion (The actual test)
    assert "The Internet" in driver.title, f"Error: Got title '{driver.title}' instead."
    
    # 5. ALWAYS quit the driver, or the cloud computer will hang forever
    driver.quit()