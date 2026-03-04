# don't know the list of columns & rows?
# what's the Type of data like , int , string , date etc?
# missing values?

# we use the pre-defind python library methodical : info()

# number of rows & columns
# column Name
# int64 , float64 , object
# non null counts
# memory usage of the data fram

import pandas as pd

koch_bhi = pd.read_csv( "C:\\Users\\HP\\Desktop\\Pandas\\Biggeners-Level\\Books.csv")

print("Displaying the info of data set : ")
print(koch_bhi.info())
