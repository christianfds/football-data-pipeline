# rabbitmq_consumer.py
import pika
import json
import logging
import time
from config import RABBITMQ_HOST, RABBITMQ_USER, RABBITMQ_PASS, QUEUE_NAME

logger = logging.getLogger(__name__)


class RabbitMQConsumer:
    def __init__(self, message_handler):
        self.host = RABBITMQ_HOST
        self.credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
        self.queue_name = QUEUE_NAME
        self.connection = None
        self.channel = None
        self.message_handler = message_handler
        logger.info("RabbitMQConsumer initialized")

    def connect(self):
        """Connect to RabbitMQ with retry."""
        logger.info("Attempting to connect to RabbitMQ")
        while True:
            try:
                self.connection = pika.BlockingConnection(
                    pika.ConnectionParameters(
                        host=self.host, credentials=self.credentials
                    )
                )
                self.channel = self.connection.channel()
                self.channel.queue_declare(queue=self.queue_name)
                logger.info("Successfully connected to RabbitMQ")
                break
            except Exception as e:
                logger.warning(f"Waiting for RabbitMQ: {e}")
                time.sleep(5)

    def start_consuming(self):
        """Start consuming messages."""

        def callback(ch, method, properties, body):
            try:
                message = body.decode("utf-8")
                data = json.loads(message)
                logger.info(f"Received message: {data}")
                self.message_handler(data)
                ch.basic_ack(delivery_tag=method.delivery_tag)
                logger.info("Message processed and acknowledged")
            except Exception as e:
                logger.error(f"Error processing message: {e}")
                # Note: In production, you might want to handle retries or dead letter queues

        self.channel.basic_consume(queue=self.queue_name, on_message_callback=callback)
        logger.info("Started consuming messages")
        self.channel.start_consuming()

    def close(self):
        """Close the connection."""
        if self.connection:
            self.connection.close()
            logger.info("RabbitMQ connection closed")
