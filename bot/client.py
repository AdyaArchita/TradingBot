import os
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger("trading_bot.client")

class TradingClient:
    """
    Wrapper for the Binance API Client configured for Futures Testnet.
    """
    def __init__(self, api_key: str = None, api_secret: str = None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            logger.error("API Key or Secret missing. Check your .env file.")
            raise ValueError("API Key and Secret must be provided.")

        try:
            # Initialize client with testnet=True to point to the testnet environment
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            
            # Additional safety: explicitly set Futures endpoint to Testnet for clarity
            self.client.F_API_URL = 'https://testnet.binancefuture.com/fapi'
            
            logger.info("Binance Client initialized for Futures Testnet.")
        except Exception as e:
            logger.exception("Failed to initialize Binance Client: %s", str(e))
            raise

    def check_connection(self):
        """
        Verifies connectivity to the Binance server.
        """
        try:
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet API.")
            return True
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error("Connectivity check failed: %s", str(e))
            return False

    def get_account_balance(self, asset: str = "USDT"):
        """
        Fetches the current account statistics for a specific asset.
        """
        try:
            account_data = self.client.futures_account()
            # Find the specific asset in the assets list
            for a in account_data.get("assets", []):
                if a["asset"] == asset:
                    return {
                        "asset": a["asset"],
                        "balance": a["walletBalance"],
                        "marginBalance": a["marginBalance"],
                        "availableBalance": a["availableBalance"]
                    }
            return None
        except Exception as e:
            logger.error("Failed to fetch account info: %s", str(e))
            raise
