# Replacingindexes Missing values.

import pandas as pd

data = {
 
 "Name" : ["Hashir" , None , "Baber" , None , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , None, 5200 , 5100 , 4900],
 "Performance" : [None , 85 , None , 77 , 83]

}

hdl = pd.DataFrame(data)
print(hdl)

# Missing indexes Replacing with values

print("\nMissing indexes Replacing with values: ")
hdl.fillna(45 , inplace=True)
print(hdl)

#Auto replacing / Mean find kr ky us hissab sy values add kr dy ga
# hdl['salary'].fillin(hdl['salary'].mean()  , inplace=True)
#print(hdl)