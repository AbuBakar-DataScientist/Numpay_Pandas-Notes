# Deleting Missing values.

import pandas as pd

data = {
 
 "Name" : ["Hashir" , None , "Baber" , None , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , None, 5200 , 5100 , 4900],
 "Performance" : [None , 85 , None , 77 , 83]

}

hdl = pd.DataFrame(data)
print(hdl)


print("\nUpdated Data: ")
hdl.dropna(inplace=True)
print(hdl)

