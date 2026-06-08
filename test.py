import pandas as pd

test_data = pd.read_excel("MOCK_DATA (2).xlsx")
print(test_data)

pd.set_option('display.max_columns', None)
print(test_data)

print(test_data.head())

#print(type(test_data["price"][0]))

test_data['price'] = test_data ['price'].replace('[\\$]','' , regex=True)
print(test_data['price'])
print(type(test_data['price']))

test_data['price'] = test_data ['price'].astype(float)

print(test_data['price'])

revenue = test_data[["bank", "price"]].groupby("bank").sum()
print(revenue)

quantity_of_products = test_data[["bank", "quantity"]].groupby("bank").sum()
print(quantity_of_products)

average_price = (revenue["price"] / quantity_of_products["quantity"]).to_frame()
average_price = average_price.rename(columns = {0: 'Average Price'})
print(average_price)