#head(any integer) if empty it will display first 5 rows by default.
#tail() same laki head.

import pandas as pd

koch_bhi = pd.read_csv("Books.csv")

print("Display 5 rows of first : ")
print(koch_bhi.head())

print("Display 10 rows of last : ")
print(koch_bhi.tail(10))