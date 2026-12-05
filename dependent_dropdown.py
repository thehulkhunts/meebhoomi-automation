
import pandas as pd

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ==================================================
# MAIN AUTOMATION FUNCTION
# ==================================================

def run_automation():

    # --------------------------------------------------
    # 1. DEFINE PROJECT PATHS
    # --------------------------------------------------

    project_dir = Path(__file__).resolve().parent

    excel_path = project_dir / "input" / "land_details.xlsx"

    html_path = (project_dir / "land_form.html").as_uri()


    # --------------------------------------------------
    # 2. READ EXCEL FILE
    # --------------------------------------------------

    df = pd.read_excel(excel_path)

    print("\nExcel records loaded:")
    print(df)


    # --------------------------------------------------
    # 3. INITIALIZE RESULT LISTS
    # --------------------------------------------------

    successful_records = []
    failed_records = []

    driver = None


    try:

        # --------------------------------------------------
        # 4. LAUNCH CHROME
        # --------------------------------------------------

        driver = webdriver.Chrome()

        wait = WebDriverWait(driver, 10)


        # --------------------------------------------------
        # 5. OPEN LOCAL PRACTICE WEBSITE
        # --------------------------------------------------

        driver.get(html_path)


        # --------------------------------------------------
        # 6. FUNCTION TO SELECT DROPDOWN OPTIONS
        # --------------------------------------------------

        def select_option(element_id, expected_text):

            dropdown = Select(
                driver.find_element(By.ID, element_id)
            )

            for option in dropdown.options:

                if (
                    option.text.strip().lower()
                    == str(expected_text).strip().lower()
                ):

                    dropdown.select_by_value(
                        option.get_attribute("value")
                    )

                    print(
                        f"Selected {element_id}: {expected_text}"
                    )

                    return

            raise Exception(
                f"Option '{expected_text}' not found in {element_id}"
            )


        # --------------------------------------------------
        # 7. PROCESS EACH EXCEL RECORD
        # --------------------------------------------------

        for index, row in df.iterrows():

            record_number = index + 1

            owner_name = str(row["Landowner"]).strip()

            print("\n================================")
            print(f"Processing record {record_number}")
            print("================================")

            try:

                # Select District

                select_option(
                    "district",
                    row["District"]
                )


                # Wait until Mandal options are populated

                wait.until(
                    lambda d: any(
                        option.text.strip().lower()
                        == str(row["Mandal"]).strip().lower()

                        for option in Select(
                            d.find_element(By.ID, "mandal")
                        ).options
                    )
                )


                # Select Mandal

                select_option(
                    "mandal",
                    row["Mandal"]
                )


                # Wait until Village options are populated

                wait.until(
                    lambda d: any(
                        option.text.strip().lower()
                        == str(row["Village"]).strip().lower()

                        for option in Select(
                            d.find_element(By.ID, "village")
                        ).options
                    )
                )


                # Select Village

                select_option(
                    "village",
                    row["Village"]
                )


                # Enter land details

                survey = driver.find_element(By.ID, "survey")
                owner = driver.find_element(By.ID, "owner")
                category = driver.find_element(By.ID, "category")

                survey.clear()
                owner.clear()
                category.clear()

                survey.send_keys(str(row["Survey_No"]))
                owner.send_keys(owner_name)
                category.send_keys(str(row["Category"]))


                # Clear the previous result message

                result_element = driver.find_element(
                    By.ID, "result"
                )

                driver.execute_script(
                    "arguments[0].textContent = '';",
                    result_element
                )


                # Submit form

                driver.find_element(By.ID, "submit").click()


                # Verify the result for this specific record

                wait.until(
                    lambda d: owner_name in
                    d.find_element(By.ID, "result").text
                )

                result = driver.find_element(
                    By.ID, "result"
                )

                print("Submission result:", result.text)


                # Store successful record

                successful_records.append({
                    "Record": record_number,
                    "Landowner": owner_name,
                    "Status": "Success"
                })

                print(
                    f"Record {record_number} processed successfully."
                )


            except Exception as e:

                # Handle individual record failure

                print(
                    f"\nERROR processing record {record_number}"
                )

                print("Error type:", type(e).__name__)
                print("Error details:", str(e))

                failed_records.append({
                    "Record": record_number,
                    "Landowner": owner_name,
                    "Status": "Failed",
                    "Error": type(e).__name__ + ": " + str(e)
                })

                print("Moving to the next record...")


    finally:

        # --------------------------------------------------
        # 8. CLOSE CHROME
        # --------------------------------------------------

        if driver is not None:

            driver.quit()

            print("\nChrome browser closed.")


    # --------------------------------------------------
    # 9. FINAL EXECUTION SUMMARY
    # --------------------------------------------------

    print("\n================================")
    print("AUTOMATION EXECUTION SUMMARY")
    print("================================")

    print("Total records:", len(df))

    print("Successful records:", len(successful_records))

    print("Failed records:", len(failed_records))


    print("\nSUCCESSFUL RECORDS:")

    for record in successful_records:

        print(record)


    print("\nFAILED RECORDS:")

    for record in failed_records:

        print(record)


    print("\nAutomation completed.")


# ==================================================
# ALLOW DIRECT EXECUTION OF THIS FILE TOO
# ==================================================

if __name__ == "__main__":

    run_automation()
