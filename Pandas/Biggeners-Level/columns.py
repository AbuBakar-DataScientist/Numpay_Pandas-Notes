
# Selecting columns
# Syntex : any = ok["column name"]
# Multiple column Syntex : any = ok["one" , "two" , "upto.."]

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

# Single column
single = ok["Name"]
print("\nSingle column")
print(single)

# Multiple column
multi = ok [ ["Name" , "Salary" ] ]
print("\n Multi column")
print(multi)
