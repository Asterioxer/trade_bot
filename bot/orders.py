import click
from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.logging_config import get_logger
from bot.client import BinanceClient

logger = get_logger("bot.orders")

class OrderManager:
    """
    Manages futures order placement and formatting results/summaries in CLI.
    """
    def __init__(self, binance_client: BinanceClient):
        self.binance_client = binance_client
        self.client = binance_client.get_client()

    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
        """
        Places a MARKET order on Binance Futures.
        """
        params = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity
        }
        
        logger.debug("Requesting MARKET order with params: %s", params)
        try:
            # python-binance uses futures_create_order for futures.
            response = self.client.futures_create_order(**params)
            logger.debug("Received MARKET order response: %s", response)
            
            result = {
                "order_id": response.get("orderId") or response.get("algoId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type") or response.get("orderType"),
                "status": response.get("status") or response.get("algoStatus"),
                "executed_qty": response.get("executedQty") or response.get("quantity", "0.0"),
                "avg_price": response.get("avgPrice", "0.0"),
                "raw_response": response
            }
            return result
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error("Failed to place MARKET order. Error: %s", e)
            raise
        except Exception as e:
            logger.error("Unexpected error placing MARKET order: %s", e)
            raise

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> dict:
        """
        Places a LIMIT order on Binance Futures.
        """
        params = {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "quantity": quantity,
            "price": str(price),
            "timeInForce": "GTC"
        }
        
        logger.debug("Requesting LIMIT order with params: %s", params)
        try:
            response = self.client.futures_create_order(**params)
            logger.debug("Received LIMIT order response: %s", response)
            
            result = {
                "order_id": response.get("orderId") or response.get("algoId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type") or response.get("orderType"),
                "status": response.get("status") or response.get("algoStatus"),
                "executed_qty": response.get("executedQty") or response.get("quantity", "0.0"),
                "avg_price": response.get("avgPrice", "0.0"),
                "raw_response": response
            }
            return result
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error("Failed to place LIMIT order. Error: %s", e)
            raise
        except Exception as e:
            logger.error("Unexpected error placing LIMIT order: %s", e)
            raise

    def place_stop_market_order(self, symbol: str, side: str, quantity: float, stop_price: float) -> dict:
        """
        Places a STOP_MARKET order on Binance Futures.
        """
        params = {
            "symbol": symbol,
            "side": side,
            "type": "STOP_MARKET",
            "quantity": quantity,
            "stopPrice": str(stop_price)
        }
        
        logger.debug("Requesting STOP_MARKET order with params: %s", params)
        try:
            response = self.client.futures_create_order(**params)
            logger.debug("Received STOP_MARKET order response: %s", response)
            
            result = {
                "order_id": response.get("orderId") or response.get("algoId"),
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type") or response.get("orderType"),
                "status": response.get("status") or response.get("algoStatus"),
                "executed_qty": response.get("executedQty") or response.get("quantity", "0.0"),
                "avg_price": response.get("avgPrice", "0.0"),
                "raw_response": response
            }
            return result
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error("Failed to place STOP_MARKET order. Error: %s", e)
            raise
        except Exception as e:
            logger.error("Unexpected error placing STOP_MARKET order: %s", e)
            raise

    @staticmethod
    def print_order_summary(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None) -> None:
        """
        Prints a beautifully formatted summary box of the order parameters before placement.
        """
        price_str = f"{price:.4f}" if price is not None else "N/A"
        stop_price_str = f"{stop_price:.4f}" if stop_price is not None else "N/A"
        
        # Select side color
        side_color = "green" if side == "BUY" else "red"
        
        click.echo("")
        click.secho("+--------------------------------------------------------+", fg="cyan")
        click.secho("|                    ORDER SUMMARY                       |", fg="cyan", bold=True)
        click.secho("+--------------------------------------------------------+", fg="cyan")
        click.echo(f"|  Symbol:      {symbol:<40} |")
        click.echo("|  Side:        ", nl=False)
        click.secho(f"{side:<40}", fg=side_color, bold=True, nl=False)
        click.echo(" |")
        click.echo(f"|  Type:        {order_type:<40} |")
        click.echo(f"|  Quantity:    {quantity:<40} |")
        click.echo(f"|  Price:       {price_str:<40} |")
        click.echo(f"|  Stop Price:  {stop_price_str:<40} |")
        click.secho("+--------------------------------------------------------+", fg="cyan")
        click.echo("")

    @staticmethod
    def print_order_result(result: dict) -> None:
        """
        Prints a beautifully formatted order execution result box.
        """
        click.echo("")
        click.secho("+--------------------------------------------------------+", fg="green")
        click.secho("|  [SUCCESS] Order placed successfully!                  |", fg="green", bold=True)
        click.secho("+--------------------------------------------------------+", fg="green")
        click.echo(f"|  Order ID:     {str(result['order_id']):<39} |")
        click.echo(f"|  Symbol:       {result['symbol']:<39} |")
        
        side_color = "green" if result['side'] == "BUY" else "red"
        click.echo("|  Side:         ", nl=False)
        click.secho(f"{result['side']:<39}", fg=side_color, bold=True, nl=False)
        click.echo(" |")
        
        click.echo(f"|  Type:         {result['type']:<39} |")
        click.echo(f"|  Status:       {result['status']:<39} |")
        click.echo(f"|  Executed Qty: {str(result['executed_qty']):<39} |")
        click.echo(f"|  Avg Price:    {str(result['avg_price']):<39} |")
        click.secho("+--------------------------------------------------------+", fg="green")
        click.echo("")
