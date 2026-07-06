
import random
import statistics
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
import matplotlib.pyplot as plt

def simulate(start_balance, lot_size, tp, sl, win_rate, trades_day, days, sims):
    profit_win = lot_size * 100 * tp
    loss_loss = lot_size * 100 * sl
    results=[]
    curves=[]
    for _ in range(sims):
        bal=start_balance
        curve=[bal]
        for _ in range(trades_day*days):
            if random.random() < win_rate:
                bal += profit_win
            else:
                bal -= loss_loss
            curve.append(bal)
        results.append(bal-start_balance)
        curves.append(curve)
    avg=statistics.mean(results)
    med=statistics.median(results)
    worst=min(results)
    best=max(results)
    losing=sum(r<0 for r in results)/sims*100
    return avg,med,best,worst,losing,results,curves

def run():
    avg,med,best,worst,losing,results,curves=simulate(
        float(cap.get()),float(lot.get()),float(tp.get()),float(sl.get()),
        float(win.get())/100,int(trades.get()),int(days.get()),int(sims.get()))
    out.delete("1.0",tk.END)
    out.insert(tk.END,f"Average Profit : ${avg:,.2f}\n")
    out.insert(tk.END,f"Median Profit  : ${med:,.2f}\n")
    out.insert(tk.END,f"Best Month     : ${best:,.2f}\n")
    out.insert(tk.END,f"Worst Month    : ${worst:,.2f}\n")
    out.insert(tk.END,f"Losing Months  : {losing:.2f}%\n")
    plt.figure(figsize=(8,4))
    plt.hist(results,bins=40)
    plt.title("Monthly Profit Distribution")
    plt.xlabel("Profit ($)")
    plt.ylabel("Frequency")
    plt.show()
    plt.figure(figsize=(8,4))
    for c in curves[:100]:
        plt.plot(c,alpha=0.15)
    plt.title("Sample Equity Curves")
    plt.xlabel("Trades")
    plt.ylabel("Balance")
    plt.show()

root=tk.Tk()
root.title("Gold Strategy Monte Carlo Simulator")
fields=[
("Starting Capital","100000"),
("Lot Size","5"),
("TP ($)","1"),
("SL ($)","20"),
("Win Rate %","97"),
("Trades/Day","5"),
("Trading Days","20"),
("Simulations","10000")]
vars=[]
for i,(lab,val) in enumerate(fields):
    tk.Label(root,text=lab).grid(row=i,column=0,sticky="w")
    e=tk.Entry(root)
    e.insert(0,val)
    e.grid(row=i,column=1)
    vars.append(e)
cap,lot,tp,sl,win,trades,days,sims=vars
ttk.Button(root,text="Run Simulation",command=run).grid(row=8,columnspan=2,pady=5)
out=ScrolledText(root,width=50,height=10)
out.grid(row=9,columnspan=2)
root.mainloop()
