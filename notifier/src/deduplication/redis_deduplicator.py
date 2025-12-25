import hashlib
import logging
import redis
from config import REDIS_HOST, REDIS_PORT, REDIS_DB

logger = logging.getLogger(__name__)


class RedisDeduplicator:

    def __init__(self, ttl_seconds=604800):  # 24 hours default
        self.redis_client = redis.Redis(
            host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB, decode_responses=True
        )
        self.ttl_seconds = ttl_seconds
        logger.info("RedisDeduplicator initialized")

    def _generate_key(self, recipient, message_uuid):
        """Generate unique key for recipient-message combination."""
        # content = f"{recipient}:{message_uuid}"
        # return f"sent:{hashlib.md5(content.encode()).hexdigest()}"

        # Simplyfied key without hashing for easier debugging
        return f"sent:{recipient}:{message_uuid}"

    def is_duplicate(self, recipient, message_uuid):
        """Check if message was already sent to recipient."""
        key = self._generate_key(recipient, message_uuid)
        return self.redis_client.exists(key)

    def mark_as_sent(self, recipient, message_uuid):
        """Mark message as sent to recipient."""
        key = self._generate_key(recipient, message_uuid)
        self.redis_client.setex(key, self.ttl_seconds, "1")
        logger.debug(f"Marked as sent: {key}")
