import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import get_logger

logger = get_logger("bot.client")

class BinanceClient:
    """
    Wrapper around python-binance Client to handle Binance Futures Testnet connection.
    """
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        logger.debug("Initializing BinanceClient with testnet=%s", testnet)
        
        # Initialize the underlying python-binance client
        self.client = Client(api_key, api_secret, testnet=testnet)
        
        # Testnet futures uses https://testnet.binancefuture.com.
        # python-binance automatically configures futures API endpoints for testnet if testnet=True is passed to Client.
        logger.info("BinanceClient successfully initialized and configured for Futures Testnet.")

    def get_client(self) -> Client:
        """
        Returns the underlying python-binance Client.
        """
        return self.client

def create_client() -> BinanceClient:
    """
    Loads API credentials from a .env file and creates a BinanceClient instance.
    Raises ValueError if API credentials are not set or are placeholders.
    """
    load_dotenv()
    
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")
    
    if not api_key or api_key.strip() in ("", "your_testnet_api_key_here"):
        raise ValueError("API_KEY is missing or invalid in .env file.")
        
    if not api_secret or api_secret.strip() in ("", "your_testnet_api_secret_here"):
        raise ValueError("API_SECRET is missing or invalid in .env file.")
        
    return BinanceClient(api_key.strip(), api_secret.strip(), testnet=True)
