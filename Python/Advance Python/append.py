import pandas as pd


df = pd.DataFrame({
    'customer_id' : [1,2,3,4,5],
    'cust_name' : ["Kunal", "Tushar", "Sahil", "Rushi", "Swapnil"],
    'order_date' : ['10/2/2026', '15/2/2026', '24/2/2026', '24/3/2026', '26/3/2026'],
    'cust_country' : ["USA" ,"India", "Germany", "UK", "USA"],
    'price' : ['250.02', '3000.78', '4523.23', '452.00', '5103.50'],
    'rating' : ['5' ,'4' ,'3', '4', '5']
})

print(df)

# df.to_csv("Customer2.csv", mode = "a", index = False)
df.to_csv("Customer2.csv", mode = "a", header = False, index = False)