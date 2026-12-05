
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Read Excel file
df = pd.read_excel("input/land-details.xlsx")

# Initialize browser
driver = webdriver.Chrome()

wait = WebDriverWait(driver, 10)

try:

    for index, row in df.iterrows():

        print(f"Processing record {index + 1}")

        # Open demonstration form
        driver.get(
            "https://www.selenium.dev/selenium/web/web-form.html"
        )

        # Find and enter landowner name
        name_field = wait.until(
            EC.visibility_of_element_located(
                (By.NAME, "my-text")
            )
        )

        name_field.clear()
        name_field.send_keys(str(row["Landowner"]))

        # Find and enter survey number
        password_field = driver.find_element(
            By.NAME, "my-password"
        )

        password_field.send_keys(str(row["Survey_No"]))

        # Submit form
        driver.find_element(
            By.CSS_SELECTOR, "button"
        ).click()

        print(
            f"Successfully processed: {row['Landowner']}"
        )

finally:
    driver.quit()
