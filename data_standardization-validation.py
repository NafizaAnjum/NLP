import re
from datetime import datetime

text = "Welcome to Jatiya Kabi Kazi Nazrul Islam University. Our next international conference on computer science will take place on 14-11-2027."

# Extract date
date = re.search(r'\d{2}-\d{2}-\d{4}', text)

if date:
    try:
        original_date = date.group()

        # Validate date
        valid_date = datetime.strptime(original_date, "%d-%m-%Y")

        # Standardize date
        standard_date = valid_date.strftime("%Y-%m-%d")

        # Replace original date
        text = text.replace(original_date, standard_date)

        print("Date is valid")
        print("Standardized Date:", standard_date)
        print("Standardized Text:", text)

    except ValueError:
        print("Invalid date")
else:
    print("No date found")