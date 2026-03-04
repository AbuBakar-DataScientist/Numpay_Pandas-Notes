

import numpy as np

arr = np.array([1,2,3,4,5,6,7])
print(arr)

print("After:")

new_arr = np.delete(arr , 0) # Multiple (arr , [2,3,7]) etc
print(new_arr)