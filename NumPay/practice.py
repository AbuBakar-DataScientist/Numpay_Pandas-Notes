import pandas as pd

sales_data = {
    "OrderID": [1,2,3,4,5,6,7,8,9,10],
    "Product": ["Shirt","Shoes","Shirt","Watch","Shoes","Watch","Bag","T-shirt","Cap","Sneakers"],
    "Category": ["Clothes","Footwear","Clothes","Accessories","Footwear","Accessories","Accessories","Clothes","Accessories","Footwear"],
    "Price": [2000,5000,2200,7000,5200,6800,3000,1500,800,6000],
    "Quantity": [2,1,3,1,2,1,5,4,6,2],
    "City": ["Lahore","Karachi","Lahore","Islamabad","Karachi","Lahore","Karachi","Islamabad","Lahore","Karachi"]
}

df = pd.DataFrame(sales_data) 

df["Revenue"] = df["Price"] * df["Quantity"]

print(df)

print(df["Revenue"].sum())

expen = df.sort_values("Price" , ascending=False).head(1)
print(expen)

top = df.sort_values("Quantity" , ascending=False).head(3)
print(top)

city = df["Revenue"] = df.groupby("City")["Price"].sum()
print(city)

product = df["Revenue"] = df.groupby("Product")["Price"].sum()
print(product)

cat = df["Revenue"] = df.groupby("Category")["Price"].sum()
print(cat)

print(df["Quantity"] > 3)


discount = 10
dis = []

for i in df["Price"]:
    less = i - (i * discount/100)
    dis.append(less)

print(dis)    