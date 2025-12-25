# rabbitmq_client.py
import pika
import time
import json
import logging
from config import RABBITMQ_HOST, RABBITMQ_USER, RABBITMQ_PASS, QUEUE_NAME

logger = logging.getLogger(__name__)


class RabbitMQClient:
    def __init__(self):
        self.host = RABBITMQ_HOST
        self.credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
        self.connection = None
        self.channel = None
        logger.info("RabbitMQClient initialized")

    def connect(self):
        """Connect to RabbitMQ with retry."""
        logger.info("Attempting to connect to RabbitMQ")
        while True:
            try:
                self.connection = pika.BlockingConnection(pika.ConnectionParameters(host=self.host, credentials=self.credentials))
                self.channel = self.connection.channel()
                self.channel.queue_declare(queue=QUEUE_NAME)
                logger.info("Successfully connected to RabbitMQ")
                break
            except Exception as e:
                logger.warning(f"Waiting for RabbitMQ: {e}")
                time.sleep(5)

    def publish_message(self, messages):
        """Publish messages to the queue. Accepts single message or list of messages."""
        if isinstance(messages, list):
            for message in messages:
                self._publish_single(message)
        else:
            self._publish_single(messages)

    def _publish_single(self, message):
        """Publish a single message."""
        body = json.dumps(message.to_dict()).encode('utf-8')
        self.channel.basic_publish(exchange='', routing_key=QUEUE_NAME, body=body)
        logger.info(f"Published message to queue: {message}")

    def close(self):
        """Close the connection."""
        if self.connection:
            self.connection.close()
            logger.info("RabbitMQ connection closed")