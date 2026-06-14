
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

# Number of stocks
n = int(input("Enter the number of stocks: "))

# Input stock details
for i in range(n):
    stock_name = input("\nEnter stock symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not found!")

# Calculate total investment
print("\nPortfolio Summary")
print("-" * 30)

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}")

print("-" * 30)
print(f"Total Investment Value = ${total_investment}")

# Save result to a text file
with open("portfolio_report.txt", "w") as file:
    file.write("Portfolio Summary\n")
    file.write("-" * 30 + "\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}\n")

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment Value = ${total_investment}\n")

print("\nReport saved as 'portfolio_report.txt'")