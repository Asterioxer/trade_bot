# Binance Futures Testnet Trading Bot

A robust, complete Python 3 trading bot CLI designed for the **Binance Futures Testnet**. Built using modern design patterns, strict input validation, formatted rich CLI output components, and comprehensive logging logic.

---

## 1. Project Overview

The project provides an end-to-end framework to securely test futures trading strategies without putting real capital at risk, leveraging Binance's API test environment. 

### Key Features
* **Beautiful ASCII UI Interface**: Custom formatted terminal summaries and execution status boards.
* **Strict Validation Pipeline**: Comprehensive type, formatting, and sanity checkers on symbol, order direction, quantity, and limit/stop thresholds before connecting to API.
* **Granular Logs**: Structured log outputs tracking requests and responses across standard out and standard error.
* **Secure Environment Setup**: Key exposure mitigation using `.env` local configurations.

---

## 2. Prerequisites

* **Python 3.8+** installed on your system.
* **Binance Futures Testnet Account**: An active account in the Testnet ecosystem to generate credentials.

---

## 3. Setup & Installation

### Step 1: Clone the Repository
Clone the repository using Git:
```bash
git clone https://github.com/Asterioxer/trade_bot.git
```

### Step 2: Navigate to the Project Directory
Change your directory to the project folder:
```bash
cd trade_bot
```

### Step 3: Install Dependencies
Install the required external packages inside your python environment:
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Copy the template environment file to `.env`:
```bash
cp .env.example .env
```
Open `.env` and fill in your generated Binance Testnet credentials:
```env
API_KEY=your_testnet_api_key_here
API_SECRET=your_testnet_api_secret_here
```

---

## 4. Generating Testnet API Keys

1. Navigate to the [Binance Futures Testnet Portal](https://testnet.binancefuture.com).
2. Log in using your credentials or register a test account.
3. Locate the **API Key** tab in the dashboard.
4. Click **Generate API Key** and securely copy the `API Key` and `Secret Key`.

---

## 5. Execution Examples

### Test Connectivity
Verify that the credentials and network connection to the testnet are active:
```bash
python cli.py test-connection
```

### Place a Market Order
Buy `0.001` BTC using a market execution order:
```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a Limit Order
Sell `0.001` BTC when the price reaches `50000.00`:
```bash
python cli.py place-order --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

### Place a Stop Market Order
Buy `0.001` BTC if the price breaks above `95000.00`:
```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 95000
```

---

## 6. Project Architecture

```
trading_bot/
  bot/
    __init__.py
    client.py            # API connection wrappers & handlers
    orders.py            # Order management and terminal graphics rendering
    validators.py        # String/Float sanity validation checkers
    logging_config.py    # Log configurations for console and disk outputs
  cli.py                 # Click command line entrypoint group
  .env.example           # Example local environments
  README.md              # User instructions and documentation
  requirements.txt       # Project python libraries
```

---

## 7. Design Assumptions

* **Symbol Pattern**: Valid symbols must use uppercase format, terminate with `USDT`, and have a minimum length of 6 characters (e.g. `BTCUSDT`, `ETHUSDT`).
* **Time in Force**: Limit orders are configured to default to `GTC` (Good 'Til Cancelled).
* **Stop Triggering**: Stop market orders require a single `stop_price` parameter triggering stop executions directly on Binance's matching engine.
* **No Real Money**: The client explicitly initializes the environment using `testnet=True` to eliminate any possible real-money exposure risks.

---

## 8. Log Structure (`trading_bot.log`)

* Log outputs are written to the current working directory inside the `trading_bot.log` file.
* Log levels are handled strategically:
  * **Console (Stdout/Stderr)**: Configured at `INFO` level to report high-level events without cluttering interactive tasks.
  * **Disk File (`trading_bot.log`)**: Configured at `DEBUG` level. Captures fully-detailed API request parameters and JSON responses for deep inspection and debugging.
* Log Formatter format: `%(asctime)s | %(levelname)s | %(name)s | %(message)s`
