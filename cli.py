import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from typing import Optional
import os
from dotenv import load_dotenv

from bot.client import get_binance_client
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.orders import place_order
from bot.logging_config import setup_logging

# Load environment variables
load_dotenv()

app = typer.Typer(help="Binance Futures Testnet Trading Bot")
console = Console()
logger = setup_logging()

@app.command()
def order(
    symbol: str = typer.Option(..., prompt=True, help="Trading pair symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., prompt=True, help="Order side (BUY / SELL)"),
    order_type: str = typer.Option(..., "--type", "-t", prompt="Order Type (MARKET / LIMIT / STOP_MARKET)", help="Type of order"),
    quantity: float = typer.Option(..., prompt=True, help="Quantity to trade"),
    price: Optional[float] = typer.Option(None, help="Price for LIMIT or STOP_MARKET orders")
):
    """
    Place a new order on Binance Futures Testnet.
    """
    console.print(Panel.fit("[bold blue]Binance Futures Bot[/bold blue]\nInitializing order placement...", border_style="blue"))
    
    # 1. Validation
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        
        # If order type requires a price and it's not provided via CLI flag, prompt for it
        if order_type in ['LIMIT', 'STOP_MARKET'] and price is None:
            price_input = typer.prompt("Please enter the price for your order", type=float)
            price = price_input
            
        price = validate_price(price, order_type)
    except ValueError as e:
        console.print(f"[bold red]Validation Error:[/bold red] {e}")
        logger.warning(f"Validation failed for user input: {e}")
        raise typer.Exit(code=1)

    # 2. Print Request Summary
    summary_table = Table(title="Order Request Summary", show_header=True, header_style="bold magenta")
    summary_table.add_column("Parameter")
    summary_table.add_column("Value")
    
    summary_table.add_row("Symbol", symbol)
    summary_table.add_row("Side", side)
    summary_table.add_row("Type", order_type)
    summary_table.add_row("Quantity", str(quantity))
    if price:
        summary_table.add_row("Price / Stop Price", str(price))
        
    console.print(summary_table)
    
    # Confirm
    confirm = typer.confirm("Do you want to proceed with placing this order?")
    if not confirm:
        console.print("[yellow]Order placement cancelled.[/yellow]")
        logger.info("User cancelled order placement.")
        raise typer.Exit()

    # 3. Execution
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
    
    if not api_key or not api_secret:
        console.print("[bold red]Configuration Error:[/bold red] API keys not found in .env file.")
        logger.error("Missing API keys in environment.")
        raise typer.Exit(code=1)

    try:
        with console.status("[bold green]Communicating with Binance Testnet...[/bold green]"):
            client = get_binance_client(api_key, api_secret)
            response = place_order(client, symbol, side, order_type, quantity, price)
            
        # 4. Success Output
        console.print("\n[bold green][SUCCESS] Order Placed Successfully![/bold green]")
        
        resp_table = Table(show_header=True, header_style="bold cyan")
        resp_table.add_column("Key")
        resp_table.add_column("Value")
        
        keys_to_show = ['orderId', 'symbol', 'status', 'type', 'side', 'executedQty', 'avgPrice']
        for k in keys_to_show:
            val = response.get(k, 'N/A')
            resp_table.add_row(k, str(val))
            
        console.print(resp_table)
        
    except ValueError as e:
        # Expected business logic errors or API errors
        console.print(f"\n[bold red][FAILED] Order Failed:[/bold red] {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        # Unexpected errors
        console.print(f"\n[bold red][ERROR] Unexpected Error:[/bold red] {e}")
        logger.error(f"Unhandled exception in CLI: {e}", exc_info=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
