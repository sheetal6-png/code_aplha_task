# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 130,
    "MSFT": 300
}

# Ask user for stock and quantity
stock_name = input("Enter stock name (AAPL/TSLA/GOOGL/MSFT): ").upper()
quantity = int(input("Enter quantity: "))

# Calculate investment
if stock_name in stock_prices:
    total = stock_prices[stock_name] * quantity
    print(f"Total investment in {stock_name}: ${total}")
else:
    print("Stock not found!")
