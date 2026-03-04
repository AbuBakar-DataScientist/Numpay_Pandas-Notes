import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900]
}

multi = pd.DataFrame(data)
print(multi)

# Ascending=True: Ascending & Ascending=False: Descending.
# Multiple columns.
multi.sort_values(by=["Age" , "Salary"] , ascending=[True , False] , inplace=True)
print("\nSorted Data:")
print(multi)

