import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- THE SETUP FIXTURE ---
# The @pytest.fixture decorator tells Pytest: "Run this for every test"
@pytest.fixture
def driver():
    # 1. Setup Headless Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless") 
    chrome_options.add_argument("--no-sandbox") 
    chrome_options.add_argument("--disable-dev-shm-usage") 
    
    # 2. Start the browser
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    
    # 3. Hand the driver over to the test function
    yield driver 
    
    # 4. TEARDOWN: This runs automatically after the test finishes, even if it crashes!
    driver.quit()


# --- THE TEST CASES ---

def test_verify_homepage_title(driver):
    """Test Case 1: Verifies the homepage loads correctly."""
    driver.get("https://the-internet.herokuapp.com/")
    assert "The Internet" in driver.title, f"Error: Got title '{driver.title}' instead."


def test_valid_login(driver):
    """Test Case 2: Verifies a user can log in with correct credentials."""
    driver.get("https://the-internet.herokuapp.com/login")
    
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    # Explicit wait to ensure the success banner has time to load
    wait = WebDriverWait(driver, 5)
    success_banner = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    
    assert "You logged into a secure area!" in success_banner.text, "Login success message not found!"


def test_invalid_login(driver):
    """Test Case 3: Verifies the system rejects bad passwords."""
    driver.get("https://the-internet.herokuapp.com/login")
    
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("WrongPassword")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    wait = WebDriverWait(driver, 5)
    error_banner = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    
    assert "Your password is invalid!" in error_banner.text, "Error message did not appear for bad password!"


def test_checkbox_selection(driver):
    """Test Case 4: Verifies checkboxes can be toggled."""
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    
    # Find both checkboxes on the page
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
    checkbox_1 = checkboxes[0]
    checkbox_2 = checkboxes[1]
    
    # By default on this site, Checkbox 1 is unchecked and Checkbox 2 is checked.
    # Let's click Checkbox 1 to check it.
    if not checkbox_1.is_selected():
        checkbox_1.click()
        
    # Assert that Checkbox 1 is now checked
    assert checkbox_1.is_selected() == True, "Checkbox 1 failed to select."