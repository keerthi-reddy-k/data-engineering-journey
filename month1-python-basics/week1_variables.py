# Day 1 - Variables and Data Types
# My name
name = "Keerthi"
# My age
age = 23
# Am I a data engineer yet?
is_data_engineer = False
# My learning goal
goal="Become a data engineer by 2027"

# Print everything
print(name)
print(age)
print(is_data_engineer)
print(goal)

# ============
# STRINGS
# ============

#Basic string
city = "Hyderabad"

# String with number inside
company = "Accenture 2024"

# Finding length of a string
print(len(city))

# Converting to uppercase
print(city.upper())

# Converting to lowercase
print(city.lower())

# Replacing a word
print(company.replace("Accenture", "Dream Company"))

# Joining two strings together
first_name = "Keerthi"
last_name = "Reddy"
full_name = first_name + " " + last_name
print(full_name)

# ==============
# Numbers & Math
# ==============

# Total records you recieved
total_records = 50000

# Invalid records found
invalid_records = 3000

# Valid records after cleaning
valid_records = total_records - invalid_records

# Percentage of invalid data
invalid_percentage = (invalid_records / total_records) * 100

# Print results
print("Total Records:", total_records)
print("Invalid Records:", invalid_records)
print("Valid Records:", valid_records)
print("Invalid Percentage:", invalid_percentage)

#======================
# IF / ELSE CONDITIONS
# =======================

# Check if a country value is valid
country = "Canada"
valid_countries = ["India", "USA", "UK", "Germany"]

if country in valid_countries:
    print("Valid country - Keep the record")
else:
    print("Invalid country - Remove the record")

# Check if record count is too low
record_count = 90000
if record_count > 150000:
    print("Large dataset - needs heavy processing")
elif record_count > 50000:
    print("Medium dataset - normal processing")
else:
    print("Small dataset - light processing")