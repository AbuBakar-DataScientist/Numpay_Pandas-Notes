# default values filling with any value for future data replacing.
# eg: (3) for 1d_array & ((3,3)) for 2d_array
# np.ones(shape , value)

import numpy as np

filled_arrray = np.full((3,2) , 9)
print(filled_arrray)