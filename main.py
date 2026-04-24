import ccxt
import time

exchange = ccxt.binance()

symbol = 'BTC/USDT'

while True:
    try:
        ticker = exchange.fetch_ticker(symbol)
        precio = ticker['last']

        print(f'Precio actual: {precio}')

        if precio > 30000:
            print("Precio alto, posible venta")
        else:
            print("Precio bajo, posible compra")

        time.sleep(10)

    except Exception as e:
        print("Error:", e)
        time.sleep(10)
