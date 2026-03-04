import numpy as np

arr = np.array([ 1, 2, np.inf , 4 , 5 , -np.inf])

cleaned_arr = np.nan_to_num(arr , posinf=999 , neginf=777) # positive : poinf & Negative : neinf.

print(cleaned_arr)