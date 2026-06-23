def stock_tracker():
    prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 140,
        "AMZN": 170,
        "MSFT": 320
    }

    portfolio = {}
    total = 0

    print("📈 Stock Portfolio Tracker")
    print("Type 'done' to finish\n")

    while True:
        stock = input("Enter stock name: ").upper()

        if stock == "DONE":
            break

        if stock not in prices:
            print("❌ Stock not found")
            continue

        quantity = int(input("Enter quantity: "))

        if stock in portfolio:
            portfolio[stock] += quantity
        else:
            portfolio[stock] = quantity

    print("\n📊 PORTFOLIO SUMMARY")

    for stock, qty in portfolio.items():
        value = prices[stock] * qty
        total += value
        print(f"{stock} x {qty} = ₹{value}")

    print("\n💰 TOTAL INVESTMENT =", total)


# 👇 THIS IS IMPORTANT (MISSING THA)
stock_tracker()