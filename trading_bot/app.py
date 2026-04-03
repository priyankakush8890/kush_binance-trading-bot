import tkinter as tk
from tkinter import messagebox
from bot.client import BinanceClient
from bot.orders import format_order_response
from bot.logging_config import setup_logging

def run_order():
    api_key = api_key_entry.get()
    api_secret = api_secret_entry.get()
    symbol = symbol_entry.get()
    side = side_var.get()
    order_type = type_var.get()
    quantity = float(quantity_entry.get())
    price = price_entry.get()
    stop_price = stop_price_entry.get()

    price = float(price) if price else None
    stop_price = float(stop_price) if stop_price else None

    try:
        client = BinanceClient(api_key, api_secret)
        order = client.place_order(symbol, side, order_type, quantity, price=price, stop_price=stop_price)
        response = format_order_response(order)
        messagebox.showinfo("Order Result", f"Order Summary:\n{response}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI Setup
root = tk.Tk()
root.title("Binance Futures Trading Bot")

setup_logging()

tk.Label(root, text="API Key").grid(row=0, column=0)
api_key_entry = tk.Entry(root, width=40)
api_key_entry.grid(row=0, column=1)

tk.Label(root, text="API Secret").grid(row=1, column=0)
api_secret_entry = tk.Entry(root, width=40, show="*")
api_secret_entry.grid(row=1, column=1)

tk.Label(root, text="Symbol").grid(row=2, column=0)
symbol_entry = tk.Entry(root)
symbol_entry.grid(row=2, column=1)

tk.Label(root, text="Side").grid(row=3, column=0)
side_var = tk.StringVar(value="BUY")
tk.OptionMenu(root, side_var, "BUY", "SELL").grid(row=3, column=1)

tk.Label(root, text="Order Type").grid(row=4, column=0)
type_var = tk.StringVar(value="MARKET")
tk.OptionMenu(root, type_var, "MARKET", "LIMIT", "STOP_LIMIT").grid(row=4, column=1)

tk.Label(root, text="Quantity").grid(row=5, column=0)
quantity_entry = tk.Entry(root)
quantity_entry.grid(row=5, column=1)

tk.Label(root, text="Price (for LIMIT)").grid(row=6, column=0)
price_entry = tk.Entry(root)
price_entry.grid(row=6, column=1)

tk.Label(root, text="Stop Price (for STOP_LIMIT)").grid(row=7, column=0)
stop_price_entry = tk.Entry(root)
stop_price_entry.grid(row=7, column=1)

tk.Button(root, text="Place Order", command=run_order).grid(row=8, column=0, columnspan=2)

root.mainloop()
