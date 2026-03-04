

import numpy as np

arr_2d = np.array([[1,2,3],[4,5,6]])
print(arr_2d)

print("After:")

# axis=0 : will dlt whole row & axis=1 will dlt whole column in 2d_array
new_arr = np.delete(arr_2d , 0 , axis=0 ) 
print(new_arr)