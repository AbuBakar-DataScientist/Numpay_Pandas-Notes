import pandas as pd


#creatin data file
data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber"],
 "Age" : [20 , 22 , 23],
 "City" : ["pindi" , "raja bazar" , "kurri road"]

}

ab = pd.DataFrame(data)
print(ab)

# Saving data file into different extentions like csv , jeson & exel.

#ab.to_csv("CSV_file.csv")
ab.to_excel("Excel_file.xlsx" , index=False) # // index remove krny kyle ( , index = false)
