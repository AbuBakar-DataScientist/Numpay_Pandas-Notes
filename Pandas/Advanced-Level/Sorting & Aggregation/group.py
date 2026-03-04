import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [19 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900]
}

ab = pd.DataFrame(data)
print(ab)

grouped = ab.groupby("Age")["Salary"].sum()
print("\nUpdated Data:")
print(grouped)