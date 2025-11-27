import calendar

# Print all month names
for month in calendar.month_name:
    if month:  # avoids printing empty string at index 0
        print(month)
