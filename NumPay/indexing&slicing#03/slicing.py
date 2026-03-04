# slicing
# array[star:stop:step]

import numpy as np

arr = np.array([10,20,30,40,50,])

print(arr[1:3]) # 1 to 2
print(arr[:2])  # 0 to 2
print(arr[::2]) # every second element
print(arr[::-1]) # revers array
