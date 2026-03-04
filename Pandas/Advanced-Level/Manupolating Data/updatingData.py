import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900],
 "Performance" : [18 , 85 , 78 , 77 , 83]

}

upt = pd.DataFrame(data)
print(upt)

# Updating Data
# loc = location : 0 = index jiski value update krni hai : (salary\column Name )= jo krni hai update : 

upt.loc[0 , 'Salary'] = 55000
print("\nUpdated Data : ")
print(upt)

#changing name / string
upt.loc[4 , 'Name'] = 'han g'
print(upt)