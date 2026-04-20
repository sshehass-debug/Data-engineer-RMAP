#basics.py --understaning variables

# variables are containers for storing data values. 
# In Python, you can create a variable and assign it a value using the-
# -assignment operator (=).
# In python you don't need to declare the type of variable,-
# -it is inferred from the value you assign to it.

# string text date
engineer_name = 'sheharali'
company_name = 'GCP'
role = 'data engineer'

print(f"My name is {engineer_name}")
print(f"I work at {company_name}")
print(f"My role is {role}")

#integer (whole numbers)
years_of_experience = 5
projects_completed = 3
team_size = 5

print(f"i have {years_of_experience} years of experience")
print(f"I have completed {projects_completed} projects")
print(f"I manage a team of {team_size}")

#float (decimal numbers)
average_rating = 4.5
salary_lakhs = 11
project_success_rate = 0.95

print(f"\nAverage rating: {average_rating}/5")
print(f"Success rate: {project_success_rate * 100}%")

#Boolean (True or False)
is_certified = False
is_GCP_experienced= True
is_begineer= False

print(f"\n is_certified: {is_certified}")
print(f"is_GCP_experienced: {is_GCP_experienced}")
print(f"is_begineer: {is_begineer}")

#none (represents the absence of a value)
current_project = None
print(f"\nCurrent project: {current_project}")  


