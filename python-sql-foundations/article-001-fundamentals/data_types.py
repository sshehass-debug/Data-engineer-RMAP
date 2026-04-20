#data_types.py -- understanding python data types
# 1.List - ordered , mutable collections
sales_data = [12000, 15000, 18000,14000, 20000]
print(f"sales_date(list:", sales_data)
print(f"\nfirst_month_sales: {sales_data[0]}")#indexing starts from 0
print(f"last_month_sales:", sales_data[-1]) #negative indexing starts from the end
#adding to list
sales_data.append(22000)
print(f"\n updated_sales_data:",sales_data)
#list slicing
print(f"\n sales_date_for_first_three_months:", sales_data[0:3]) #slicing syntax
print(f"sales_date_for_last_two_months:", sales_data[-2:]) #slicing with negative indexing
print("\n" +"="*50 + "\n")

#2.Tuple - ordered, immutable collections
database_config  = ("localhost", 5432, "postgres", "mydb")
host, port, username, database_name = database_config #unpacking tuple
print(f"database_config: {host}:{port}/{database_name} (user: {username})")

print("\n" +"="*50 + "\n")

#3.Dictionary - unordered, mutable collections of key value pairs
employee = {
    "name": "sheharali",
    "role": "date_engineer",
    "experience": 5,
    "skills": ["python", "sql", "GCP", "Airflow"],
    "is_remote": True
}
print(f"employee_data(dictionary):")
print(f"name:{employee['name']}")
print(f"role:{employee['role']}")
print(f"experience:{employee['experience']}")
print(f"skills:{employee['skills']}")
print(f"is_remote:{employee['is_remote']}")

employee["location"] = 'Hyderabad'
print(f"location : {employee['location']}")

print(f"\n" + "="*50 +"\n")


#4.set - unordered, mutable collections of unique elements
skill_team_a ={"python", "sql", "AWS", "Docker"}
skill_team_b ={"Python", "sql", "GCP", "kubernates"}

#set operations
common_skills = skill_team_a & skill_team_b #intersection
allskills= skill_team_a | skill_team_b #union
unique_to_a = skill_team_a - skill_team_b # differance

print("\n" + "="*50 + "\n")

#Type checking
print("Type checking")
print(f"sales_data_is{type(sales_data)}")
print(f"date_config_is {type(database_config)}")
print(f"employee_data_is {type(employee)}")
print(f"skill_team_a_ is {type(skill_team_a)}")







