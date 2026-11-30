from selenium import webdriver
from selenium.webdriver.common.by import By

browser =webdriver.Edge()
try:
    browser.get("https://app.getcoy.com/login?next=/app")
    browser.maximize_window()
    title =browser.title
    assert "Coy" in title
    print(title)
    element = browser.find_element(By.XPATH, "//button[text()='Have an invite code?']")
    print("elelment foudn ",element)
    element.click()
except Exception as e:
    print(f"error occured {e}")
finally:
    input("Press Enter to close the browser...")
    browser.quit()