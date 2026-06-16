
import csv

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 185,
    "MSFT": 420,
    "NFLX": 630,
    "META": 510,
}

def display_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} → ${price}")
    print("-" * 30)
def get_portfolio():
    portfolio = {}
    print("\n💼 Enter your stock holdings (type 'done' to finish):")

    while True:
        symbol = input("\nEnter stock symbol (or 'done'): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"  ❌ '{symbol}' not found. Please choose from the list above.")
            continue

        try:
            qty = int(input(f"  Enter quantity for {symbol}: "))
            if qty <= 0:
                print("  ❌ Quantity must be a positive number.")
                continue
            if symbol in portfolio:
                portfolio[symbol] += qty
                print(f"  ✅ Updated {symbol}: total {portfolio[symbol]} shares.")
            else:
                portfolio[symbol] = qty
                print(f"  ✅ Added {symbol} x{qty}")
        except ValueError:
            print("  ❌ Invalid quantity. Please enter a whole number.")

    return portfolio

def calculate_investment(portfolio):
    results = []
    total = 0

    print("\n📊 Portfolio Summary:")
    print("=" * 45)
    print(f"  {'Stock':<8} {'Qty':>6} {'Price':>10} {'Value':>12}")
    print("-" * 45)

    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * qty
        total += value
        results.append((symbol, qty, price, value))
        print(f"  {symbol:<8} {qty:>6} ${price:>9} ${value:>11,}")

    print("=" * 45)
    print(f"  {'TOTAL INVESTMENT':>35} ${total:>11,}")
    print("=" * 45)

    return results, total

def save_results(results, total):
    choice = input("\n💾 Save results? (txt / csv / no): ").strip().lower()

    if choice == "txt":
        with open("portfolio_result.txt", "w") as f:
            f.write("Stock Portfolio Report\n")
            f.write("=" * 45 + "\n")
            f.write(f"{'Stock':<8} {'Qty':>6} {'Price':>10} {'Value':>12}\n")
            f.write("-" * 45 + "\n")
            for symbol, qty, price, value in results:
                f.write(f"{symbol:<8} {qty:>6} ${price:>9} ${value:>11,}\n")
            f.write("=" * 45 + "\n")
            f.write(f"Total Investment: ${total:,}\n")
        print("  ✅ Saved to portfolio_result.txt")

    elif choice == "csv":
        with open("portfolio_result.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price ($)", "Value ($)"])
            for symbol, qty, price, value in results:
                writer.writerow([symbol, qty, price, value])
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", total])
        print("  ✅ Saved to portfolio_result.csv")

    else:
        print("  ℹ️ Results not saved.")

def main():
    print("=" * 45)
    print("   💰 Stock Portfolio Tracker")
    print("=" * 45)

    display_available_stocks()
    portfolio = get_portfolio()

    if not portfolio:
        print("\n⚠️ No stocks entered. Exiting.")
        return

    results, total = calculate_investment(portfolio)
    save_results(results, total)

    print("\n✅ Thank you for using Stock Portfolio Tracker!\n")

if __name__ == "__main__":
    main()

