import pandas as pd

#koch_bhi = pd.read_csv("Books.csv")       // ager error aye ( , encoding = "latin1" or "uft-8") use krein
koch_bhi = pd.read_excel("Orders.xlsx")    # Excel ki file read krny kelye pehly library sy install krni hai 
                                           # Terminal mein y commomnd likhni hai ( python -m pip install openpyxl ).
print(koch_bhi)