import numpy as np

arr = np.array([ 1, 2, np.nan , 4 , 5 , np.nan])

# cleaned_arr = np.nan_to_num(arr) : Auto filled with 0 each empty number.
cleaned_arr = np.nan_to_num(arr , nan=9)
print(cleaned_arr)