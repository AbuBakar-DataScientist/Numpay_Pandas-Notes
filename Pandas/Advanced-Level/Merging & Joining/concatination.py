import pandas as pd

region1 ={
    "customersID" : [3 , 5 , 7],
    "Name" : ["Arshad" , "Muneeb" , "Hashir"]
}

dta1 = pd.DataFrame(region1)

region2 ={
    "customersID" : [9 , 5 , 1],
    "orderAmount" : [450 , 980 , 345]
}

dta2 = pd.DataFrame(region2)

# axis=1 : mean column / axis=0 : mean row. 
store = pd.concat([dta1 , dta2] , axis=1 , ignore_index=True)
print("\nUpdated Data:")
print(store)


