# np.insert (array , value , axis=none)
# insert is used for adding values at any position
# axis=0 -> rows : axis=1 -> column

import numpy as np

arr = np.array([10,20,30,40,50,60,70])
print(arr)

new_arr = np.insert(arr , 2 , 111)
print(new_arr)