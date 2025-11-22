from datetime import datetime
from dateutil.relativedelta import relativedelta

currentDate = datetime.now()
formatted_date = currentDate.strftime("%A %d-%m-%Y %H:%M:%S")
print(formatted_date)

# Code to find date difference in years
# Example: Calculate years between a birth date and current date
birth_date = datetime(1990, 5, 15)  # Replace with actual birth date
difference = relativedelta(currentDate, birth_date)
years_difference = difference.years
print(f"Years difference: {years_difference}")

