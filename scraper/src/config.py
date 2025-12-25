# config.py
import os
import logging

# Logging configuration
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# Reduce pika verbosity
logging.getLogger("pika").setLevel(logging.WARNING)

# Suppress verbose pika logs
logging.getLogger("pika").setLevel(logging.WARNING)

# RabbitMQ settings
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "user")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS", "password")
QUEUE_NAME = os.getenv("QUEUE_NAME", "scrape_queue")

# UOL settings
UOL_URL = "https://www.uol.com.br/esporte/futebol/central-de-jogos/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

# Championship names mapping
CHAMPIONSHIP_NAMES = {
    6: "Ligue 1",
    8: "Bundesliga",
    12: "Premier League",
    13: "La Liga",
    14: "Serie A",
    32: "Copa do Brasil",
    105: "FIFA Intercontinental Cup",
}

# Output file
OUTPUT_FILE = "/output/response.html"
