import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

# Selenium Grid Hub URL (default from docker-compose)
GRID_URL = "http://localhost:4444/wd/hub"

@pytest.fixture(params=["chrome", "firefox", "edge"])
def driver(request):
    """Fixture to execute tests across multiple browsers concurrently."""
    browser_name = request.param

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
    elif browser_name == "edge":
        options = webdriver.EdgeOptions()

    driver = webdriver.Remote(command_executor=GRID_URL, options=options)
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()


def test_cross_browser_title(driver):
    """Example test verifying page title on different browser nodes."""
    driver.get("https://example.com")
    assert "Example Domain" in driver.title

def test_cross_browser_element_interaction(driver):
    """Example test interacting with elements on different browser nodes."""
    driver.get("https://example.com")
    more_info_link = driver.find_element(By.LINK_TEXT, "More information...")
    more_info_link.click()
    assert "iana.org" in driver.current_url
