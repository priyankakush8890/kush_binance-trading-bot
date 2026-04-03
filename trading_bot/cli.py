import argparse
from bot.client import BinanceClient
from bot.orders import format_order_response
from bot.validators import validate_order
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--api_key", required=True, help="Binance API Key")
    parser.add_argument("--api_secret", required=True, help="Binance API Secret")
    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP_LIMIT"], help="Order type")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT)")
    parser.add_argument("--stop_price", type=float, help="Stop price (required for STOP_LIMIT)")

    args = parser.parse_args()

    # ✅ FIX: pass stop_price into validator
    validate_order(args.symbol, args.side, args.type, args.quantity, args.price, args.stop_price)

    client = BinanceClient(args.api_key, args.api_secret)
    order = client.place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        price=args.price,
        stop_price=args.stop_price
    )

    response = format_order_response(order)
    print("Order Summary:", response)

if __name__ == "__main__":
    main()
