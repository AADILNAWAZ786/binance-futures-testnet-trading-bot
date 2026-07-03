from binance.client import Client
from bot.config import API_KEY, API_SECRET
from bot.logging_config import get_logger

logger = get_logger()


class BinanceClient:

    def __init__(self):

        self.client = Client(
            api_key=API_KEY,
            api_secret=API_SECRET,
            testnet=True,
        )

        logger.info("Connected to Binance Testnet.")

    def get_client(self):
        return self.client