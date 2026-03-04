# converting multi-dimentional array to 1d array.
# Revel() : -> return view : mean's it will change the original data
# flatten() : -> return copy : mean's it will not change the original data

import numpy as np

arr_2d = np.array([[1,2,3],
                   [4,5,6]])
print(arr_2d.ravel())
print(arr_2d.flatten())