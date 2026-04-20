#Airthmetic operations
revenue=100000
costs=65000
profit=revenue-costs

print("Financial Calculations:")
print(f"Revenue:₹{revenue:,}")
print(f"costs: ₹{costs:,}")
print(f"profit:₹{profit:,}")
print(f"profit_margin:₹{(profit/revenue)*100:.2f}%")

print("\n"+"="*50+"\n")

#string operations
first_name ="Sheharali" 
last_name = "Shaik"
full_name = first_name+ " "+last_name #string concatenation

email= f"{first_name.lower()}.{last_name.lower()}@companymail.com"
print(f"full_name:{full_name}")
print(f"email: {email}")
print(f"{full_name.upper()} ")
print(f"name_length:{len(full_name)}characters")

print("\n"+"="*50+"\n")

#comparision operators
total_sales=50000
actual_sales=52000

print(f"Target met:{actual_sales>= total_sales}")
print(f"Exceeded by:{actual_sales - total_sales:,}")

if actual_sales>total_sales:
    bonas_percentage=10
    print(f"bonus_earned:{bonas_percentage}")
else:
    bonas_percentage =0
    print("No bonus this quarter")

print("\n"+"="*40 + "\n")

#Logical operators

has_python_skill = True
has_sql_skill = True
has_GCP_skill = True
is_qualified = has_sql_skill and has_python_skill
print(f"Qualified foe Data Engineer Role:{is_qualified}")

is_cloud_engineer= has_GCP_skill and has_python_skill and has_sql_skill

print(f"Cloud engineer:{is_cloud_engineer}")

print("\n" +"="*50 + "\n")

#List operations

monthly_sales = [42000, 52000, 48000, 61000, 58000, 63000]

print(f"Total sales:{sum(monthly_sales):,}")
print(f"Average sales:{sum(monthly_sales)/len(monthly_sales):,.2f}")
print(f"Highest nonth sale: {max(monthly_sales):,}")
print(f"Lowest month sale: {min(monthly_sales):,}")
print(f"Total Months: {len(monthly_sales)}")
 

print("\n"+ "="*50 + "\n")







