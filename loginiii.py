from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()
driver.maximize_window()

email = "en23it301053@medicaps.ac.in"
password = "@Hir23092003"

login_url = "https://medicaps.pod.ai/?next=aHR0cHM6Ly9tZWRpY2Fwcy5wb2QuYWkvZC9raU5kSEMv"

try:
    driver.get(login_url)

    wait = WebDriverWait(driver, 15)

    email_field = wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

    password_field = wait.until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )

    email_field.send_keys(email)
    password_field.send_keys(password)

    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    login_button.click()

    print("Email invalid:",
          email_field.get_attribute("aria-invalid"))

    input("Inspect the browser. Press Enter to close...")

except Exception as e:
    print("Error occurred:", e)

    input("Press Enter to close the browser...")

finally:
    driver.quit()