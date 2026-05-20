from bot.client import get_client
from binance.exceptions import BinanceAPIException
import logging
from bot.logging_config import *

client = get_client()


def market_order(symbol, side, quantity):
  try: 
       logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")

       res = client.futures_create_order(
        symbol= symbol,
        side =side,
        type="MARKET",
        quantity = quantity
       )
      
       logging.info(f"Order Response: {res}")
       return res
       
       
  

  except BinanceAPIException as e:
        print("Binance API error:", e)
        logging.error(f"Binance API Error: {e}")

  except Exception as e:
        print("Unexpected error:", e)


def limit_order(symbol, side, quantity, price):

    try:
        
        logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")
        res = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        
        logging.info(f"Order Response: {res}")

        return res
        
    


    except BinanceAPIException as e:
        print("Binance API Error:", e)
        logging.error(f"Binance API Error: {e}")

    except Exception as e:
        print("Unexpected Error:", e)        