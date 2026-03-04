import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900]
}

single = pd.DataFrame(data)
print(single)

# Ascending=True: Ascending & Ascending=False: Descending
single.sort_values(by="Age" , ascending=True , inplace=True)
print("\nSorted Data:")
print(single)

