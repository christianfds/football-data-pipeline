# notifier.py
import logging
from messaging.rabbitmq_consumer import RabbitMQConsumer
from notifications.pushbullet_sender import PushbulletSender
from deduplication.redis_deduplicator import RedisDeduplicator
from shared.match import Match

logger = logging.getLogger(__name__)


class NotifierOrchestrator:
    def __init__(self, rabbitmq_consumer, pushbullet_sender):
        self.rabbitmq_consumer = rabbitmq_consumer
        self.pushbullet_sender = pushbullet_sender
        logger.info("NotifierOrchestrator initialized")

    def handle_match_message(self, data):
        """Handle incoming match message."""
        try:
            match = Match.from_dict(data)
            logger.info(f"Processing match: {match.home_team} vs {match.away_team}")

            # Format notification message
            notification_text = (
                f"Match: {match.home_team} vs {match.away_team}\n"
                f"Date: {match.date} at {match.time}\n"
                f"Score: {match.score_home}-{match.score_away}\n"
                f"Championship: {match.championship}"
            )

            # Send Pushbullet notification
            self.pushbullet_sender.send_notification(
                match.id, "Football Match Update", notification_text
            )
            logger.info("Match notification sent")

        except Exception as e:
            logger.error(f"Error handling match message: {e}")

    def run(self):
        """Start the notifier."""
        logger.info("Starting notifier orchestration")
        self.rabbitmq_consumer.connect()
        try:
            self.rabbitmq_consumer.start_consuming()
        except KeyboardInterrupt:
            logger.info("Notifier stopped by user")
        finally:
            self.rabbitmq_consumer.close()
        logger.info("Notifier orchestration completed")


def main():
    logger.info("Starting notifier application")
    try:
        # Dependency injection
        deduplicator = RedisDeduplicator()
        pushbullet_sender = PushbulletSender(deduplicator)
        rabbitmq_consumer = RabbitMQConsumer(message_handler=None)  # Will set later

        orchestrator = NotifierOrchestrator(rabbitmq_consumer, pushbullet_sender)

        # Set the message handler to the orchestrator's method
        rabbitmq_consumer.message_handler = orchestrator.handle_match_message

        orchestrator.run()
    except Exception as e:
        logger.error(f"Notifier failed to start: {e}")
        raise


if __name__ == "__main__":
    main()
