from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logging
from typing import Dict, Any, Optional

logger = setup_logging()

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> Dict[str, Any]:
    """
    Places an order on Binance Futures Testnet.
    """
    logger.info(f"Attempting to place {order_type} {side} order for {quantity} {symbol} at price {price}")
    
    try:
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }
        
        if order_type == 'LIMIT':
            params['timeInForce'] = 'GTC'  # Good Till Canceled
            params['price'] = price
        elif order_type == 'STOP_MARKET':
            params['stopPrice'] = price
            
        # Place the order
        response = client.futures_create_order(**params)
        
        logger.info(f"Order placed successfully. Response: {response}")
        return response
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception occurred: Status: {e.status_code}, Message: {e.message}")
        raise ValueError(f"Binance API Error: {e.message}")
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception occurred: {e}")
        raise ValueError(f"Network error while communicating with Binance: {e}")
    except Exception as e:
        logger.error(f"An unexpected error occurred while placing order: {e}", exc_info=True)
        raise ValueError(f"Unexpected error: {e}")
