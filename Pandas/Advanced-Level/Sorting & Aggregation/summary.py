import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900]
}

find = pd.DataFrame(data)
print(find)

# Aggeregations
avg_salary = find["Salary"].mean()
print("\nUpdated Data:")
print(avg_salary)

