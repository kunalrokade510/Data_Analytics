import pandas as pd

df = pd.DataFrame({
    'customer_id' : [1,2,3,4,5],
    'cust_name' : ["Kunal", "Tushar", "Sahil", "Rushi", "Swapnil"],
    'order_date' : ['10/2/2026', '15/2/2026', '24/2/2026', '24/3/2026', '26/3/2026'],
    'cust_country' : ["USA" ,"India", "Germany", "UK", "USA"]
})

print(df)

# df.to_csv("customer.csv", index = False)
df.to_excel("customer1.xlsx", index = False)