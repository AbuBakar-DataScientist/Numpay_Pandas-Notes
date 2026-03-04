import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900],
 "Performance" : [18 , 85 , 78 , 77 , 83]

}

# Showin simle inserted data
ok = pd.DataFrame(data)
print("Sample data fram :")
print(ok)

# Now the describe functions are performing
print("Descriptive sattistics :")
print(ok.describe())

# Explanations:

# Descriptive sattistics :
#              Age       Salary  Performance
# count   5.000000     5.000000     5.000000  // Total numbers are data entries
# mean   20.400000  4940.000000    68.200000  // mean = total sum of values / total numbers of values
# std     2.073644   270.185122    28.261281  // standered divition : small=colse(3,4,5,6,7 are clsoe to 5) , large = far(21,33,50,77,97 are far to 50)
# min    18.000000  4500.000000    18.000000  // Minimum values
# 25%    19.000000  4900.000000    77.000000  // (First Quartile – Q1) 25% = value jahan tak 25% data aa chuka hota hai
# 50%    20.000000  5000.000000    78.000000  // (Median) 50% = middle value
# 75%    22.000000  5100.000000    83.000000  // (Third Quartile ) 75% = value jahan 75% data complete ho jata hai
# max    23.000000  5200.000000    85.000000  // Maximum values
