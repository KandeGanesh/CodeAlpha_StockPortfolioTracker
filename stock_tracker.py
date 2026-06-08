stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400
}

total_investment = 0

print("=== Stock Portfolio Tracker ===")

n = int(input("Enter number of stocks you own: "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        investment = stocks[stock_name] * quantity
        total_investment += investment

        print(f"{stock_name}: {quantity} shares × ${stocks[stock_name]} = ${investment}")
    else:
        print("Stock not found!")

print("\nTotal Investment Value = $", total_investment)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value = ${total_investment}")

print("Result saved in portfolio.txt")