from flask import Flask, render_template, request
from bot.client import BinanceClient
from bot.orders import format_order_response
from bot.logging_config import setup_logging

app = Flask(__name__)
setup_logging()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        api_key = request.form["api_key"]
        api_secret = request.form["api_secret"]
        symbol = request.form["symbol"]
        side = request.form["side"]
        order_type = request.form["type"]
        quantity = float(request.form["quantity"])
        price = request.form.get("price")
        stop_price = request.form.get("stop_price")

        price = float(price) if price else None
        stop_price = float(stop_price) if stop_price else None

        try:
            client = BinanceClient(api_key, api_secret)
            order = client.place_order(symbol, side, order_type, quantity, price=price, stop_price=stop_price)
            response = format_order_response(order)
            return render_template("index.html", result=response)
        except Exception as e:
            return render_template("index.html", error=str(e))

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
