import pandas as pd

data = {
 
 "Name" : ["Hashir" , "Adnan" , "Baber" , "Hassan" , "Adeeb"],
 "Age" : [20 , 22 , 23 ,19 , 18],
 "Salary" : [4500 , 5000 , 5200 , 5100 , 4900],
 "Performance" : [18 , 85 , 78 , 77 , 83]

}

adding = pd.DataFrame(data)
print(adding)

# Adding column 

adding.insert( 0 , "EployeeID" , [1 ,2 , 3 ,4 ,5])
print("\nUpdated Data")
print(adding)