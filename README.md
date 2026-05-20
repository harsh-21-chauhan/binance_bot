# Binance Futures Trading Bot

A simplified Python trading bot for Binance Futures Testnet (USDT-M) built as part of the Python Developer Intern assignment.

The application supports placing MARKET and LIMIT orders through a command-line interface with proper validation, logging, and exception handling.

---

# Features

- Place MARKET orders
- Place LIMIT orders
- Support BUY and SELL sides
- Command-line interface using argparse
- Input validation
- Structured project architecture
- Logging of API requests, responses, and errors
- Exception handling for invalid inputs and API failures
- Binance Futures Testnet integration

---

# Project Structure

```bash
binance_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── cli.py
│
├── logs/
│   └── trading.log
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md