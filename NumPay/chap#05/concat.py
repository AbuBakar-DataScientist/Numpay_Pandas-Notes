# np.concate((arr1 , arr2) , axis =0)
# axis 0 > vertical stacking
# axis 1 > horizontal stacking

import numpy as np

arr1 = np.array([1,2,3,5])
arr2 = np.array([8,7,5])

new_arr = np.concatenate((arr1 , arr2) , axis=0)
print(new_arr)