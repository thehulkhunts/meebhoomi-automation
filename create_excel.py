
import pandas as pd
from pathlib import Path

# Create input folder if it doesn't exist
Path("input").mkdir(exist_ok=True)

# Land records data
data = [
    {
        "District": "Annamayya",
        "Mandal": "vayalpad",
        "Village": "Village1",
        "Survey_No": "125/2",
        "Landowner": "Ramesh",
        "Category": "1A"
    },
    {
        "District": "Annamayya",
        "Mandal": "vayalpad",
        "Village": "Village2",
        "Survey_No": "126/1",
        "Landowner": "Suresh",
        "Category": "1B"
    },
    {
        "District": "Annamayya",
        "Mandal": "vayalpad",
        "Village": "Village3",
        "Survey_No": "127/3",
        "Landowner": "Arjun",
        "Category": "1A"
    },
    {
        "District": "Tirupati",
        "Mandal": "renigunta",
        "Village": "Village4",
        "Survey_No": "130/1",
        "Landowner": "Prakash",
        "Category": "1A"
    },
    {
        "District": "Tirupati",
        "Mandal": "renigunta",
        "Village": "Village5",
        "Survey_No": "128/1",
        "Landowner": "Ravi",
        "Category": "1B"
    },
    {
        "District": "Nellore",
        "Mandal": "sullurpet",
        "Village": "Village6",
        "Survey_No": "131/2",
        "Landowner": "Mahesh",
        "Category": "1B"
    },
    {
        "District": "Nellore",
        "Mandal": "sullurpet",
        "Village": "Village7",
        "Survey_No": "129/2",
        "Landowner": "Kumar",
        "Category": "1A"
    }
]

# Convert data into DataFrame
df = pd.DataFrame(data)

# Save Excel file
output_file = "input/land_details.xlsx"
df.to_excel(output_file, index=False)

print("Excel file created successfully!")
print("File location:", output_file)
print("\nExcel records:")
print(df)
