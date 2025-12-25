import time
import logging
import schedule
from messaging.rabbitmq_client import RabbitMQClient
from data.data_fetcher import DataFetcher
from data.data_parser import DataParser
from data.data_transformer import DataTransformer

logger = logging.getLogger(__name__)


class ScraperOrchestrator:
    def __init__(self, rabbitmq_client, data_fetcher, data_parser, data_transformer):
        self.rabbitmq_client = rabbitmq_client
        self.data_fetcher = data_fetcher
        self.data_parser = data_parser
        self.data_transformer = data_transformer
        logger.info("ScraperOrchestrator initialized")

    def run(self):
        logger.info("Starting scraper orchestration")
        # Connect to RabbitMQ
        self.rabbitmq_client.connect()

        # Fetch HTML
        html = self.data_fetcher.fetch_html()

        # Parse data
        teams, matches = self.data_parser.parse_matches(html)

        # Transform data
        filtered_matches = self.data_transformer.transform_matches(teams, matches)

        # Publish each match
        logger.info(f"Publishing {len(filtered_matches)} matches")
        self.rabbitmq_client.publish_message(filtered_matches)

        # Close connection
        self.rabbitmq_client.close()
        logger.info("Scraper orchestration completed")


def main():
    logger.info("Starting scheduled scraper application")

    # Create dependencies once for reuse
    rabbitmq_client = RabbitMQClient()
    data_fetcher = DataFetcher()
    data_parser = DataParser()
    data_transformer = DataTransformer()
    orchestrator = ScraperOrchestrator(
        rabbitmq_client, data_fetcher, data_parser, data_transformer
    )

    def scrape_job():
        logger.info("Running scheduled scrape job")
        try:
            orchestrator.run()
            logger.info("Scheduled scrape job completed successfully")
        except Exception as e:
            logger.error(f"Scheduled scrape job failed: {e}")

    # Schedule to run every 10 minutes
    schedule.every(10).minutes.do(scrape_job)
    logger.info("Scraper scheduled to run every 10 minutes")

    # Run immediately on start
    logger.info("Running initial scrape job on startup")
    scrape_job()

    # Keep running and check for scheduled jobs
    logger.info("Entering scheduler loop")
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
