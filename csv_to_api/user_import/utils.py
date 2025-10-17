import csv
import  string
import random
import re

def handle_uploaded_file(file, name):
    with open(name, 'wb+') as destination:
        for chunk in file.chunks():
            destination.write(chunk)

def rand_str():
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(10))


def parse_csv(path):
    data = []
    with open(path) as csvfile:
        csv_reader = csv.DictReader(csvfile)
        for row in csv_reader:
            data.append(row)
        return data

def validate_email(email):
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.fullmatch(regex, email):
        return True
    else:
        return False

def validate_row(row):
    row['valid'] = True
    row['reason'] = ""
    row['errors'] = [];

    if not row.get('name', '').strip():
        row['valid'] = False
        row['errors'].append("Name is empty.")

    if not validate_email(row.get('email', '')):
        row['valid'] = False
        row['errors'].append("Invalid email.")

    try:
        age = int(row.get('age', -1))
        if not (0 < age < 120):
            row['valid'] = False
            row['errors'].append("Age must be between 0 and 120.")

    except ValueError:
        row['valid'] = False
        row['errors'].append("Age is not a number")
    return row

