# axis=0 -> rows : axis=1 -> column
#broadcast : only when the array is square matrix: same rows same column like (2,2) , (4,4) etc.

import numpy as np

arr_2d = np.array([[1,2] , [4,5]])
print(arr_2d)

print("After")

new_2d = np.insert(arr_2d , 1 , [45,75] , axis=0)
print(new_2d)