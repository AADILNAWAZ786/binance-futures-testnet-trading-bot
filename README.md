# Binance Futures Testnet Trading Bot

A simple Python CLI application that places **Market** and **Limit** orders on the **Binance Futures Testnet (USDT-M)**. The project demonstrates clean code structure, input validation, logging, and exception handling.

---

## Features

- Place **MARKET** orders
- Place **LIMIT** orders
- Supports both **BUY** and **SELL**
- Command Line Interface (CLI)
- Input validation
- Structured logging
- Exception handling
- Modular project structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── venv/
```

---

## Requirements

- Python 3.10 or above
- Binance Futures Testnet Account
- API Key
- API Secret

---

## Installation

### Clone Repository

```bash
git clone <repository_url>
cd trading_bot
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

Do **not** commit your `.env` file.

---

## Running the Application

### Market BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### Market SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### Limit BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

---

### Limit SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

## Sample Output

```
============================================================
ORDER REQUEST
============================================================
Symbol       : BTCUSDT
Side         : BUY
Order Type   : MARKET
Quantity     : 0.001
============================================================

============================================================
ORDER RESPONSE
============================================================
Order ID      : 18765678860
Symbol        : BTCUSDT
Status        : FILLED
Side          : BUY
Type          : MARKET
Quantity      : 0.0010
Executed Qty  : 0.0010
Price         : 0.00
Average Price : 62167.100000
============================================================
✓ Order processed successfully.
============================================================
```

---

## Validation

The application validates:

- Trading Symbol
- BUY / SELL
- MARKET / LIMIT
- Quantity must be greater than zero
- Price is mandatory for LIMIT orders

Example:

```
Reason : Quantity must be greater than 0.
```

---

## Logging

Logs are stored in:

```
logs/trading.log
```

The application logs:

- Connection status
- Order requests
- Successful responses
- API errors
- Network errors

Example:

```
2026-07-03 22:57:06 | INFO | Connected to Binance Testnet.
2026-07-03 22:57:06 | INFO | MARKET Order Request | Symbol=BTCUSDT | Side=BUY | Quantity=0.001
2026-07-03 22:57:08 | INFO | Market Order Success | OrderID=18765678860 | Symbol=BTCUSDT | Side=BUY | Status=FILLED
```

---

## Error Handling

The application handles:

- Invalid user input
- Binance API errors
- Network failures
- Unexpected exceptions

---

## Assumptions

- Binance Futures Testnet API credentials are valid.
- The user has sufficient testnet balance.
- Internet connectivity is available.
- The trading symbol exists on Binance Futures Testnet.

---

## Technologies Used

- Python 3
- python-binance
- Click
- python-dotenv
- Python logging

---

## Author

**Aadil Nawaz**