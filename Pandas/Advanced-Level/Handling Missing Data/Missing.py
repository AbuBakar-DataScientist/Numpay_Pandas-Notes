# T0_Find Missing values.

import pandas as pd

data = {
 
 "Name" : ["Hashir" , None , "Baber" , None , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , None, 5200 , 5100 , 4900],
 "Performance" : [None , 85 , None , 77 , 83]

}

mis = pd.DataFrame(data)
print(mis)


print("\nUpdated Data: ")
print(mis.isnull())

# Ager y be dekhna hai k per-column mein total missing values kitni hai to : SUM(). Method use kr lo

print("\nTota Null per-column: ")
print(mis.isnull().sum())