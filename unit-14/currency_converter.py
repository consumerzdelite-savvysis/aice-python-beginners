amount = float(input("How much do you want to convert? "))

dollars_exchange_rate = 0.000719
pounds_exchange_rate = 0.000567

amount_dollars = amount / dollars_exchange_rate
amount_pounds = amount / pounds_exchange_rate

print(f"Amount in dollars: ${amount_dollars:,.2f}")
print(f"Amount in Pounds: £{amount_pounds:,.2f})

