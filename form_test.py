from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

wait = WebDriverWait(driver, 10)

# Find text field
text_box = wait.until(
    EC.visibility_of_element_located((By.NAME, "my-text"))
)

# Enter data
text_box.send_keys("Ramesh")

# Find password field
password_box = driver.find_element(By.NAME, "my-password")

password_box.send_keys("Test123")

# Find submit button
submit_button = driver.find_element(By.CSS_SELECTOR, "button")

submit_button.click()

print("Form submitted:", driver.title)

driver.quit()