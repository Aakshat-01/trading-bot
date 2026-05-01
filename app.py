import streamlit as st
import os
from dotenv import load_dotenv

from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price

# Load API keys
load_dotenv()

st.set_page_config(page_title="Binance Futures Bot", layout="centered")
st.title("📈 Binance Futures Testnet Bot")

api_key = os.getenv("BINANCE_TESTNET_API_KEY")
api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

if not api_key or not api_secret:
    st.error("⚠️ API credentials missing. Please configure `.env` file first.")
    st.stop()

# Sidebar for inputs
st.sidebar.header("Order Parameters")
symbol = st.sidebar.text_input("Symbol", value="BTCUSDT").upper()
side = st.sidebar.selectbox("Side", ["BUY", "SELL"])
order_type = st.sidebar.selectbox("Order Type", ["MARKET", "LIMIT", "STOP_MARKET"])

quantity = st.sidebar.number_input("Quantity", value=0.01, step=0.01, format="%.3f")

price = None
if order_type in ["LIMIT", "STOP_MARKET"]:
    price = st.sidebar.number_input("Price / Stop Price", value=60000.0, step=100.0, format="%.2f")

if st.sidebar.button("🚀 Place Order"):
    try:
        # 1. Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
        
        # 2. Execution
        with st.spinner(f"Placing {order_type} {side} order for {quantity} {symbol}..."):
            client = get_binance_client(api_key, api_secret)
            response = place_order(client, symbol, side, order_type, quantity, price)
            
        st.success("✅ Order Placed Successfully!")
        st.json(response)
        
    except ValueError as e:
        st.error(f"❌ Error: {e}")
    except Exception as e:
        st.error(f"❌ Unexpected Error: {e}")
