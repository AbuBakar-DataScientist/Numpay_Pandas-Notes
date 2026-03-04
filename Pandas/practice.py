import pandas as pd
customers ={
    "customersID" : [3 , 5 , 7],
    "Name" : ["Arshad" , "Muneeb" , "Hashir"]
}

dta1 = pd.DataFrame(customers)

orders ={
    "customersID" : [9 , 5 , 1],
    "orderAmount" : [450 , 980 , 345]
}

data2 = pd.DataFrame(orders)

store = pd.merge(dta1 , data2 , on="customersID" , how='left')
print(store)