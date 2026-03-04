# Filtering Rows
# based on single condition : how = ok[ok["salary"] > 5000 ]
# based on multiple conditions : how = ok[(ok["salary"] > 5000) & (ok["salary"] < 6000) ]

import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900],
 "Performance" : [18 , 85 , 78 , 77 , 83]

}

ok = pd.DataFrame(data)

# Showin simle inserted data
print("Sample data fram :")
print(ok)

# Single condition
high_salary = ok [ok["Salary" ] > 5000]
print("\nName of high salary")
print(high_salary)

# multi condition ( & / or )
multi = ok [(ok["Salary" ] > 4500) & (ok["Salary" ] < 5000) ]
print("\nMulti conditions")
print(multi)
