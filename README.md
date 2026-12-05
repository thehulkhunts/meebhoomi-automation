# MeeBhoomi Automation Practice Project

A Python + Selenium practice project that reads sample land-record data
from an Excel workbook and enters each record into a **local HTML
practice form**.

> **Important:** This project is for learning and demonstration. It does
> not connect to the official MeeBhoomi or any Andhra Pradesh government
> website, and it does not submit or save records to a government
> database. Use only fictional/sample data in this public repository.

## 1. What this project does

The program:

1.  Reads records from `input/land_details.xlsx` using Pandas.
2.  Opens Google Chrome using Selenium.
3.  Loads the local practice form in `land_form.html`.
4.  Selects the District, Mandal, and Village dropdowns in sequence.
5.  Enters the Survey Number, Landowner, and Category.
6.  Submits each record to the local practice form.
7.  Reports successful and failed records in the terminal.
8.  Continues to the next record if an individual record fails.

The dropdowns are dependent: the available Mandals depend on the
selected District, and the available Villages depend on the selected
Mandal.

## 2. Project structure

Keep the files in the following locations:

``` text
meebhoomi-automation/
│
├── input/
│   └── land_details.xlsx
│
├── output/
│   └── .gitkeep
│
├── main.py
├── dependent_dropdown.py
├── land_form.html
│
├── create_excel.py
├── selenium_test.py
├── form_test.py
├── excel_selenium_integration.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Important files

  -----------------------------------------------------------------------
  File or folder                      Purpose
  ----------------------------------- -----------------------------------
  `main.py`                           Main entry point. Starts the
                                      automation.

  `dependent_dropdown.py`             Contains the Selenium automation
                                      and execution summary.

  `land_form.html`                    Local HTML practice form used by
                                      Selenium.

  `input/land_details.xlsx`           Excel workbook containing the
                                      records to process.

  `requirements.txt`                  Python packages required by the
                                      project.

  `create_excel.py`                   Helper script for creating sample
                                      Excel data.

  `selenium_test.py`                  Checks that Selenium can launch
                                      Chrome.

  `form_test.py`                      Practice script for testing form
                                      interaction.

  `excel_selenium_integration.py`     Earlier practice script for Excel
                                      and Selenium integration.

  `output/`                           Reserved for generated output
                                      files; the current script prints
                                      its summary in the terminal.
  -----------------------------------------------------------------------

Run the project from the repository's root folder so the relative paths
and local form are easy to locate.

## 3. Prerequisites

Install these on your computer:

-   Python 3
-   Google Chrome
-   Git (if you are cloning the repository)

Check that Python and pip are available:

``` bash
python --version
python -m pip --version
```

Check that Google Chrome is installed and can be opened.

Selenium 4 includes Selenium Manager, which can usually obtain the
compatible browser driver automatically. You normally do not need to
download ChromeDriver separately.

## 4. Get the project

If you are using Git:

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd meebhoomi-automation
```

Replace `<YOUR_GITHUB_REPOSITORY_URL>` with the URL of your GitHub
repository.

Alternatively, download the repository ZIP from GitHub, extract it, and
open the `meebhoomi-automation` folder in VS Code.

## 5. Install Python dependencies

Open a terminal in the project root folder (the folder containing
`main.py`) and run:

``` bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file should contain:

``` text
pandas
openpyxl
selenium
```

## 6. Prepare the Excel input

Open:

``` text
input/land_details.xlsx
```

The first row must contain these exact column headings:

  District    Mandal      Village    Survey_No   Landowner   Category
  ----------- ----------- ---------- ----------- ----------- ----------
  Annamayya   vayalpad    Village1   125/2       Ramesh      1A
  Annamayya   vayalpad    Village2   126/1       Suresh      1B
  Annamayya   vayalpad    Village3   127/3       Arjun       1A
  Tirupati    renigunta   Village5   128/1       Ravi        1B
  Nellore     sullurpet   Village7   129/2       Kumar       1A

These are fictional practice values. You can add more rows, but the
District, Mandal, and Village values must match the options configured
in `land_form.html`.

### Excel input rules

-   Do not rename the required column headings.
-   Keep the workbook at `input/land_details.xlsx`, or update the path
    in the Python script if you intentionally use a different filename
    or location.
-   Each row represents one record to process.
-   Check spelling carefully. A Village that is not available under the
    selected Mandal will fail for that record.
-   Save the workbook before running the program.
-   Do not commit real, confidential, or personal land records to a
    public repository.

## 7. Run the automation

From the project root folder, execute:

``` bash
python main.py
```

The program should:

1.  Read and display the Excel records.
2.  Open Chrome.
3.  Load the local `land_form.html` practice page.
4.  Process the rows one by one.
5.  Print the result and final success/failure counts.
6.  Close Chrome when processing finishes.

You can also run the automation module directly:

``` bash
python dependent_dropdown.py
```

For normal use, prefer `python main.py`.

## 8. Understand the terminal summary

At the end, the program prints:

-   Total records
-   Successful records
-   Failed records
-   A list of successful records
-   A list of failed records, including the exception type

A failed row does not necessarily stop the whole run. The script catches
errors for each row and attempts to continue with the next row.

**Note:** The current HTML form displays a success message in the
browser. The current project does not use a database or a backend
service to permanently store submitted records. The success/failure
summary is printed in the terminal; it is not currently exported to an
Excel report.

## 9. Troubleshooting

### `ModuleNotFoundError`

Install the project dependencies again:

``` bash
python -m pip install -r requirements.txt
```

### Excel file not found

Confirm that the file exists at:

``` text
input/land_details.xlsx
```

Check the spelling and underscore in `land_details.xlsx`. Run the
command from the project root folder.

### Chrome does not start

-   Confirm Google Chrome is installed.
-   Update Chrome if it is very old.
-   Check your internet connection because Selenium Manager may need to
    obtain a browser driver.
-   Read the complete Selenium error shown in the terminal.

### District, Mandal, or Village is not found

-   Confirm the Excel value matches an option in `land_form.html`.
-   Check that the Mandal belongs to the selected District.
-   Check that the Village belongs to the selected Mandal.
-   Check spelling and remove unintended spaces.

### The program cannot find an HTML element

Confirm that `land_form.html` contains the element IDs expected by the
script:

-   `district`
-   `mandal`
-   `village`
-   `survey`
-   `owner`
-   `category`
-   `submit`
-   `result`

If you change the HTML IDs, update the corresponding selectors in
`dependent_dropdown.py`.

## 10. How the two main Python files work together

``` text
main.py
   |
   | imports and calls run_automation()
   v
dependent_dropdown.py
   |
   +--> Reads input/land_details.xlsx
   |
   +--> Opens land_form.html in Chrome
   |
   +--> Selects dependent dropdowns
   |
   +--> Enters and submits each practice record
   |
   +--> Prints execution summary
```

`main.py` is intentionally small. The automation implementation is kept
in `dependent_dropdown.py`.

## 11. Safe and responsible use

-   Use this project only with the included local practice form unless
    you have separately confirmed authorization to automate another
    system.
-   Do not attempt to bypass CAPTCHA, OTP, access controls, or other
    security protections.
-   Do not upload real landowner information, survey records,
    credentials, or other confidential data to a public GitHub
    repository.
-   The project is an educational example, not an official MeeBhoomi
    tool.

## 12. License

Add a license file if you want others to reuse, modify, and distribute
this project. Until a license is added, do not assume that the
repository grants permission to reuse its code.
