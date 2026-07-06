import random
import statistics

def simulate_month(start_balance=100000,
                   lot_size=1,
                   tp_dollars=1,
                   sl_dollars=20,
                   win_rate=0.90,
                   trades_per_day=6,
                   trading_days=20,
                   simulations=10000):

    profit_per_win = lot_size * 100 * tp_dollars
    loss_per_loss = lot_size * 100 * sl_dollars

    monthly_results = []

    for _ in range(simulations):
        balance = start_balance
        wins = losses = 0

        for _ in range(trades_per_day * trading_days):
            if random.random() < win_rate:
                balance += profit_per_win
                wins += 1
            else:
                balance -= loss_per_loss
                losses += 1

        monthly_results.append(balance - start_balance)

    avg = statistics.mean(monthly_results)
    med = statistics.median(monthly_results)
    best = max(monthly_results)
    worst = min(monthly_results)
    losing = sum(x < 0 for x in monthly_results)/simulations*100

    print("="*60)
    print("Gold Strategy Monte Carlo Simulator")
    print("="*60)
    print(f"Starting Capital : ${start_balance:,.2f}")
    print(f"Lot Size         : {lot_size}")
    print(f"Win Rate         : {win_rate*100:.2f}%")
    print(f"TP               : ${tp_dollars}")
    print(f"SL               : ${sl_dollars}")
    print(f"Trades/Month     : {trades_per_day*trading_days}")
    print("-"*60)
    print(f"Average Profit   : ${avg:,.2f}")
    print(f"Median Profit    : ${med:,.2f}")
    print(f"Best Month       : ${best:,.2f}")
    print(f"Worst Month      : ${worst:,.2f}")
    print(f"Losing Months    : {losing:.2f}%")
    print("="*60)

if __name__ == "__main__":
    simulate_month(
        start_balance=100000,
        lot_size=5,
        tp_dollars=1,
        sl_dollars=20,
        win_rate=0.97,
        trades_per_day=5,
        trading_days=20,
        simulations=10000
    )
