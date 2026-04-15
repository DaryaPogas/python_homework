#Task2
import csv
import traceback
import os
import custom_module

def read_employees():
    employees_dict = {}
    rows = []

    try:
        with open('../csv/employees.csv', 'r') as file:
            reader = csv.reader(file)
            first_row = True

            for row in reader:
                if first_row:
                    employees_dict["fields"] = row
                    first_row = False
                else:
                    rows.append(row)

        employees_dict["rows"] = rows
        return employees_dict

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}'
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        exit()

employees = read_employees()
print(employees)


#task3 find the column index
def column_index(column_name):
    return employees["fields"].index(column_name)

employee_id_column = column_index("employee_id")
print(employee_id_column)

#task4 find the employee first name

def first_name(row_number):
    col_index = column_index("first_name")
    return employees["rows"][row_number][col_index]

print(first_name(0))

#task5 Find the Employee: a Function in a Function

def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))
    return matches

print(employee_find(1))

#task 6 lambda

def employee_find_2(employee_id):
    matches = list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id,
            employees["rows"]
        )
    )
    return matches

print(employee_find_2(1))

#task7 sort the rows by last names using a lambda
def sort_by_last_name():
    employees["rows"].sort(
        key=lambda row: row[column_index("last_name")]
    )
    return employees["rows"]

sort_by_last_name()
print(employees)

# task 8 create a dict

def employee_dict(row):
    result = {}

    for i in range(len(employees["fields"])):
        field = employees["fields"][i]

        if field != "employee_id":
            result[field] = row[i]

    return result
print(employee_dict(employees["rows"][0]))

#task 9 dict

def all_employees_dict():
    result = {}

    for row in employees["rows"]:
        emp_id = row[employee_id_column]
        result[emp_id] = employee_dict(row)

    return result
print(all_employees_dict())

#task 10 os module

def get_this_value():
    return os.getenv("THISVALUE")

print(get_this_value())

#task 11 create own module
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)

#task 12 

def read_csv_to_dict(path):
    result = {}
    rows = []

    with open(path, 'r') as file:
        reader = csv.reader(file)
        first_row = True

        for row in reader:
            if first_row:
                result["fields"] = row
                first_row = False
            else:
                rows.append(tuple(row))

    result["rows"] = rows
    return result


def read_minutes():
    minutes1 = read_csv_to_dict('../csv/minutes1.csv')
    minutes2 = read_csv_to_dict('../csv/minutes2.csv')
    return minutes1, minutes2

def create_minutes_set():
    return set(minutes1["rows"] + minutes2["rows"])
minutes1, minutes2 = read_minutes()
minutes_set = create_minutes_set()

print(minutes1)
print(minutes2)


#task 13
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1.union(set2)

minutes_set = create_minutes_set()

#task14
from datetime import datetime

def create_minutes_list():
    minutes = list(minutes_set)
    minutes = list(
        map(
            lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
            minutes
        )
    )
    return minutes

minutes_list = create_minutes_list()
print(minutes_list)

# task 15

from datetime import datetime

def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])

    converted = list(
        map(
            lambda x: (x[0], datetime.strftime(x[1], "%B %d, %Y")),
            minutes_list
        )
    )

    with open('./minutes.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(minutes1["fields"])
        for row in converted:
            writer.writerow(row)

    return converted


write_sorted_list()