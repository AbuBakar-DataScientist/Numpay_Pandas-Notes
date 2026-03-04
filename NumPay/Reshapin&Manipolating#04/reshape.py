# converting 1d array to multi-dimentional array.
# Reshaping : reshape(rows , column).
# Reshaping dose not create a copy...it will effect the orignal data. 
#if dimention match..mean even element.

import numpy as np

arr = np.array([1,2,3,4,5,6])
print(arr)

print("After Reshaping:")

arr_res = arr.reshape(2,3)
print(arr_res)
