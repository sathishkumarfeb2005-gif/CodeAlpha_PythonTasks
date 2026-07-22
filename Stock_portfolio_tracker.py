# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(f"{stock} Price: ${price}")
        print(f"Investment: ${investment}")
    else:
        print("Stock not found!")

print("\nTotal Investment:", total_investment)

# Save result
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment: ${total_investment}")

print("Result saved successfully!")