import csv
from datetime import datetime

STOCK_PRICES = {
    "AAPL": 180, "TSLA": 250, "GOOGL": 140,
    "AMZN": 175, "MSFT": 410, "NFLX": 600, "META": 480
}

def show_stocks():
    print("\n" + "="*30)
    print(f"{'Ticker':<8}{'Price':>10}")
    print("-"*30)
    for s, p in STOCK_PRICES.items():
        print(f"{s:<8}${p:>9}")
    print("="*30)

def get_portfolio():
    show_stocks()
    print("Enter stocks (or 'done')")
    portfolio = {}
    while True:
        s = input("Symbol: ").upper().strip()
        if s in ("", "DONE"): break
        if s not in STOCK_PRICES:
            print("Unknown symbol. Try again.")
            continue
        try:
            q = int(input("Qty: "))
            if q <= 0:
                print("Qty must be > 0")
                continue
        except Exception:
            print("Invalid quantity")
            continue
        portfolio[s] = portfolio.get(s, 0) + q
    return portfolio

def calc_total(portfolio):
    total = 0
    rows = []
    for s, q in portfolio.items():
        price = STOCK_PRICES[s]
        val = price * q
        total += val
        rows.append((s, q, price, val))
    return total, rows

def save_csv(rows, total):
    if input("Save to CSV? (y/n): ").lower().strip() != 'y':
        return
    fn = 'portfolio_summary.csv'
    with open(fn, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(["Stock", "Qty", "Price", "Value"])
        for r in rows:
            w.writerow(r)
        w.writerow([])
        w.writerow(["Total", "", "", total])
        w.writerow(["Generated on", datetime.now().strftime("%Y-%m-%d %H:%M")])
    print(f"Saved to {fn}")

def main():
    p = get_portfolio()
    if not p:
        print("No stocks entered. Bye.")
        return
    total, rows = calc_total(p)
    print("\n" + "-"*40)
    print(f"{'Stock':<8}{'Qty':<6}{'Price':<8}{'Value':>8}")
    print("-"*40)
    for s, q, price, val in rows:
        print(f"{s:<8}{q:<6}{price:<8}{val:>8}")
    print("-"*40)
    print(f"{'TOTAL':<22}{total:>8}")
    save_csv(rows, total)

if __name__ == '__main__':
    main()