import csv
from faker import Faker
import random

fake = Faker()

# Define number of records
num_records = 10000

# Define job titles
job_titles = ['Developer', 'Manager', 'Analyst', 'Tester', 'Designer', 'Team Lead', 'HR', 'Support']

# Open CSV file for writing
with open('employee_data.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    # Write header
    writer.writerow(['ID', 'Name', 'Email', 'Post', 'Salary'])
    
    for i in range(1, num_records + 1):
        name = fake.name()
        email = name.lower().replace(' ', '.') + '@company.com'
        post = random.choice(job_titles)
        salary = random.randint(30000, 150000)
        writer.writerow([i, name, email, post, salary])

print(f"{num_records} employee records have been generated in 'employee_data.csv'.")
