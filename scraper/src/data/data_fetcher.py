# data_fetcher.py
import requests
import logging
from config import UOL_URL, HEADERS

logger = logging.getLogger(__name__)


class DataFetcher:
    def __init__(self):
        self.url = UOL_URL
        self.headers = HEADERS
        logger.info("DataFetcher initialized")

    def fetch_html(self):
        """Fetch HTML content from UOL."""
        logger.info(f"Fetching HTML from {self.url}")
        response = requests.get(self.url, headers=self.headers)
        response.raise_for_status()
        logger.info(f"Successfully fetched HTML, length: {len(response.text)}")
        return response.text