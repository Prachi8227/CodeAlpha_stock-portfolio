# Hardcoded dictionary for stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "MSFT": 350
}

# Dictionary to store the user's stock holdings
portfolio = {}

# Input section: user enters stock symbols and quantities
while True:
    symbol = input("Enter stock symbol (or type 'done' to finish): ").upper()
    if symbol == 'DONE':
        break
    if symbol in stock_prices:
        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        except ValueError:
            print("Please enter a valid number.")
    else:
        print("Stock not found in price list.")

# Calculate and display total investment
total_value = 0
lines = ["Stock\tQty\tPrice\tTotal"]

for symbol, quantity in portfolio.items():
    price = stock_prices[symbol]
    total = price * quantity
    total_value += total
    lines.append(f"{symbol}\t{quantity}\t{price}\t{total}")

lines.append(f"Total Investment: {total_value}")
output = '\n'.join(lines)
print(output)

# Optionally save to .txt file
save = input("Save results to portfolio.txt? (y/n): ").lower()
if save == 'y':
    with open("portfolio.txt", "w") as f:
        f.write(output)
    print("Portfolio saved to portfolio.txt")
