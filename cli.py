import typer
from typing import Optional
from rich.console import Console
from rich.table import Table

from bot.logging_config import setup_logging
from bot.client import TradingClient
from bot.orders import OrderManager
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_number

app = typer.Typer(help="Binance Futures Trading Bot CLI (Testnet)")
console = Console()
logger = setup_logging()

@app.command()
def place(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", "-d", help="BUY or SELL"),
    order_type: str = typer.Option("MARKET", "--type", "-t", help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Order quantity"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Price (required for LIMIT)"),
):
    """
    Places an order on Binance Futures Testnet.
    """
    try:
        # 1. Validation
        valid_symbol = validate_symbol(symbol)
        valid_side = validate_side(side)
        valid_type = validate_order_type(order_type)
        valid_qty = validate_number(quantity, "Quantity")
        
        valid_price = None
        if valid_type == "LIMIT":
            if price is None:
                raise typer.BadParameter("Price is required for LIMIT orders.")
            valid_price = validate_number(price, "Price")

        # 2. Initialization
        tc = TradingClient()
        if not tc.check_connection():
            typer.echo("Connection check failed. Check your API keys.")
            raise typer.Exit(code=1)

        om = OrderManager(tc)

        # 3. Execution
        with console.status(f"[bold green]Placing {valid_type} order...") as status:
            response = om.place_order(
                symbol=valid_symbol,
                side=valid_side,
                order_type=valid_type,
                quantity=valid_qty,
                price=valid_price
            )

        # 4. Display Results
        table = Table(title="Order Response Details")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="magenta")

        table.add_row("Order ID", str(response.get("orderId")))
        table.add_row("Symbol", response.get("symbol"))
        table.add_row("Status", str(response.get("status")))
        table.add_row("Type", response.get("type"))
        table.add_row("Side", response.get("side"))
        table.add_row("Executed Qty", str(response.get("executedQty")))
        table.add_row("Avg Price", str(response.get("avgPrice", "0.0")))

        console.print(table)
        console.print("[bold green]SUCCESS: Order placed successfully on Testnet![/bold green]")

    except Exception as e:
        console.print(f"[bold red]ERROR: {str(e)}[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def balance():
    """
    Fetches and displays the current USDT balance (Bonus Feature).
    """
    try:
        tc = TradingClient()
        with console.status("[bold blue]Fetching balance...") as status:
            data = tc.get_account_balance("USDT")
        
        if data:
            table = Table(title="Account Balance (USDT)")
            table.add_column("Asset", style="cyan")
            table.add_column("Wallet Balance", style="green")
            table.add_column("Margin Balance", style="yellow")
            
            table.add_row(
                data["asset"],
                f"${float(data['balance']):,.2f}",
                f"${float(data['marginBalance']):,.2f}"
            )
            console.print(table)
        else:
            console.print("[yellow]USDT asset not found in account.[/yellow]")
            
    except Exception as e:
        console.print(f"[bold red]ERROR: {str(e)}[/bold red]")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
