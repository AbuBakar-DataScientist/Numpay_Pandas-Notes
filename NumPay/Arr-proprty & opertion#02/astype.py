# changing array element type : Type casting.
import numpy as np

arr = np.array([1.1 , 7.2 , 3.3 , 9.4 , 7.5])
int_arr = arr.astype(int)

print(int_arr)

print(int_arr.dtype)