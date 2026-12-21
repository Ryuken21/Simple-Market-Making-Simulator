import matplotlib.pyplot as plt
spread = 0.20
cash = 0.0
inventory = 0.0
wealth = 0.0
inventory_skew = 0.0
reference_history = []
bid_history = []
ask_history = []
inventory_history = []
wealth_history = []

customer_order = ["sell", "sell", "buy", "buy", "sell"]
reference_prices = [100.0, 100.1, 100.2, 100, 99.5]
customer_limit_prices = [99.85, 99.97, 100.30, 100.05, 99.35]

for order, current_reference_price, customer_limit_price in zip(customer_order, reference_prices, customer_limit_prices):

    quote_center = current_reference_price - inventory_skew * inventory
    bid_price = quote_center - spread / 2
    ask_price = quote_center+ spread / 2

    if order == "sell":
        if bid_price >= customer_limit_price:
            cash -= bid_price
            inventory += 1
            print("Trade is made.")
        else:
            print("Trade is not made.")
    else:
        if ask_price <= customer_limit_price:
            cash += ask_price
            inventory -= 1
            print("Trade is made.")
        else:
            print("Trade is not made.")

    wealth = cash + inventory * current_reference_price
    reference_history.append(current_reference_price)
    bid_history.append(bid_price)
    ask_history.append(ask_price)
    inventory_history.append(inventory)
    wealth_history.append(wealth)
    print(f"bidprice =, {bid_price:.2f}")
    print(f"askprice =, {ask_price:.2f}")
    print("customer limit= ", customer_limit_price)
    print(f"cash = , {cash:.2f}")
    print("inventory = ", inventory)
    print(f"wealth = , {wealth:.2f}")
print("reference price: ", reference_history)
print("bid price: ", bid_history)
print("ask price: ", ask_history)
print("inventory: ", inventory_history)
print("wealth: ", wealth_history)
rounds = list(range(1, len(reference_history)+1))
plt.figure()
plt.plot(rounds, reference_history, marker = "o", label = "reference price")
plt.plot(rounds, bid_history, marker = "o", label = "bid price")
plt.plot(rounds, ask_history, marker = "o", label = "ask price")
plt.plot(rounds, customer_limit_prices, marker = "o", label = "customer limit")
plt.xlabel("rounds")
plt.ylabel("price")
plt.title("Market Making Simulation")
plt.xticks(rounds)
plt.grid(True)
plt.legend()
plt.show()

