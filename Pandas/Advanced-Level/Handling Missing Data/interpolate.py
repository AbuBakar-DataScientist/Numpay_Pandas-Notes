import pandas as pd

data = {
    'Time' : [1,2,3,4,5],
    'Value' : [10 , None , 30 , None , 50]
}

inter = pd.DataFrame(data)
print("Simple data")
print(inter)


# axis = 0 mean ky rows & axis = 1 mean column.
inter['Value'] = inter['Value'].interpolate(method='linear' , axis=0)
print("\nUpdated Data: ")
print(inter)

