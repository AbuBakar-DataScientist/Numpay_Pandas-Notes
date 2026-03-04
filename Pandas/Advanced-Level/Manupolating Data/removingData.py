import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900],
 "Performance" : [18 , 85 , 78 , 77 , 83]

}

rem = pd.DataFrame(data)
print(rem)

# Removing Column

rem.drop(columns=['Performance' , 'Age'] , inplace=True)
print("Updated Data")
print(rem)