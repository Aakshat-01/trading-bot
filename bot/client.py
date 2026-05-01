from binance.client import Client
from binance.enums import *
from .logging_config import setup_logging

logger = setup_logging()

def get_binance_client(api_key: str, api_secret: str) -> Client:
    """
    Initializes and returns a Binance Client connected to the Futures Testnet.
    """
    try:
        # Initializing client with testnet=True
        client = Client(api_key, api_secret, testnet=True)
        
        # Explicitly setting the Futures API URL just to be absolutely certain
        # python-binance uses `https://testnet.binancefuture.com` for futures when testnet=True
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        
        logger.info("Binance client initialized successfully for testnet.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize Binance client: {e}", exc_info=True)
        raise
