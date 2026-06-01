import sys
import click
from binance.exceptions import BinanceAPIException, BinanceOrderException

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price
)
from bot.client import create_client
from bot.orders import OrderManager
from bot.logging_config import get_logger

logger = get_logger("bot.cli")

@click.group()
def cli():
    """
    Binance Futures Testnet Trading Bot Command Line Interface.
    """
    pass

@cli.command("test-connection")
def test_connection():
    """
    Test connection to Binance Futures Testnet and check API credentials validity.
    """
    click.echo("Connecting to Binance Futures Testnet...")
    try:
        client = create_client()
        # Fetching account info acts as a valid check for API connectivity and key validity
        client.get_client().futures_account()
        click.secho("[OK] Connected to Binance Futures Testnet successfully!", fg="green", bold=True)
    except ValueError as e:
        click.secho(f"[ERROR] Environment Configuration Error: {e}", fg="red", bold=True)
        sys.exit(1)
    except BinanceAPIException as e:
        click.secho(f"[ERROR] Connection failed: Binance API Error ({e.message})", fg="red", bold=True)
        sys.exit(1)
    except Exception as e:
        click.secho(f"[ERROR] Connection failed: {e}", fg="red", bold=True)
        sys.exit(1)

@cli.command("place-order")
@click.option("--symbol", type=str, required=True, help="Trading symbol (e.g. BTCUSDT)")
@click.option("--side", type=click.Choice(["BUY", "SELL"], case_sensitive=False), required=True, help="Order side (BUY or SELL)")
@click.option("--type", type=click.Choice(["MARKET", "LIMIT", "STOP_MARKET"], case_sensitive=False), required=True, help="Order type (MARKET, LIMIT, or STOP_MARKET)")
@click.option("--quantity", type=float, required=True, help="Order quantity (positive float)")
@click.option("--price", type=float, default=None, help="Order price (required for LIMIT)")
@click.option("--stop-price", type=float, default=None, help="Stop price (required for STOP_MARKET)")
def place_order(symbol, side, type, quantity, price, stop_price):
    """
    Place a MARKET, LIMIT, or STOP_MARKET order on Binance Futures Testnet.
    """
    # Normalize inputs
    symbol = symbol.upper()
    side = side.upper()
    type = type.upper()

    # 1. Run all validators
    try:
        validate_symbol(symbol)
        validate_side(side)
        validate_order_type(type)
        validate_quantity(quantity)
        validate_price(price, type)
        validate_stop_price(stop_price, type)
    except ValueError as e:
        click.secho(f"[Input Validation Error]: {e}", fg="red", bold=True)
        sys.exit(1)

    # 2-6. Initialize and place order
    try:
        # Create client (reads from .env)
        client = create_client()
        manager = OrderManager(client)
        
        # Print summary box before placement
        manager.print_order_summary(symbol, side, type, quantity, price, stop_price)
        
        # Execute order
        if type == "MARKET":
            result = manager.place_market_order(symbol, side, quantity)
        elif type == "LIMIT":
            result = manager.place_limit_order(symbol, side, quantity, price)
        elif type == "STOP_MARKET":
            result = manager.place_stop_market_order(symbol, side, quantity, stop_price)
        else:
            raise ValueError(f"Unsupported order type: {type}")
            
        # Print results box
        manager.print_order_result(result)
        
    except ValueError as e:
        click.secho(f"[Configuration Error]: {e}", fg="red", bold=True)
        sys.exit(1)
        
    except BinanceAPIException as e:
        click.echo("")
        click.secho("+--------------------------------------------------------+", fg="red")
        click.secho("|  [ERROR] Binance API Error Occurred                    |", fg="red", bold=True)
        click.secho("+--------------------------------------------------------+", fg="red")
        click.echo(f"|  Status Code:  {e.status_code:<39} |")
        click.echo(f"|  API Code:     {e.code:<39} |")
        msg = e.message[:38] if len(e.message) <= 38 else e.message[:35] + "..."
        click.echo(f"|  Message:      {msg:<39} |")
        click.secho("+--------------------------------------------------------+", fg="red")
        click.echo("")
        logger.error("Binance API Exception in CLI order placement: %s", e)
        sys.exit(1)
        
    except BinanceOrderException as e:
        click.echo("")
        click.secho("+--------------------------------------------------------+", fg="red")
        click.secho("|  [ERROR] Binance Order Error Occurred                  |", fg="red", bold=True)
        click.secho("+--------------------------------------------------------+", fg="red")
        msg = e.message[:38] if len(e.message) <= 38 else e.message[:35] + "..."
        click.echo(f"|  Message:      {msg:<39} |")
        click.secho("+--------------------------------------------------------+", fg="red")
        click.echo("")
        logger.error("Binance Order Exception in CLI order placement: %s", e)
        sys.exit(1)
        
    except Exception as e:
        click.echo("")
        click.secho("+--------------------------------------------------------+", fg="red")
        click.secho("|  [ERROR] Unexpected Exception Occurred                 |", fg="red", bold=True)
        click.secho("+--------------------------------------------------------+", fg="red")
        import traceback
        tb = traceback.format_exc().splitlines()[-1]
        msg = tb[:38] if len(tb) <= 38 else tb[:35] + "..."
        click.echo(f"|  Error:        {msg:<39} |")
        click.secho("+--------------------------------------------------------+", fg="red")
        click.echo("")
        logger.exception("Unexpected fallback exception in CLI order placement:")
        sys.exit(1)

if __name__ == "__main__":
    cli()
