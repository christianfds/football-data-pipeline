# pushbullet_sender.py
import logging
from pushbullet import Pushbullet, InvalidKeyError
from config import PUSHBULLET_API_KEY

logger = logging.getLogger(__name__)


class PushbulletSender:
    def __init__(self, deduplicator=None):
        self.api_key = PUSHBULLET_API_KEY
        self.deduplicator = deduplicator
        if not self.api_key:
            raise ValueError("PUSHBULLET_API_KEY environment variable not set")
        if self.api_key == "your_pushbullet_api_key_here":
            logger.warning(
                "Pushbullet API key is placeholder - notifications will be skipped"
            )
            self.pb = None
        else:
            try:
                self.pb = Pushbullet(self.api_key)
                logger.info("PushbulletSender initialized")
            except InvalidKeyError:
                logger.error("Invalid Pushbullet API key")
                raise

    def send_notification(self, title, message):
        """Send a Pushbullet notification with deduplication."""
        recipient = "pushbullet"  # Default recipient identifier
        
        # Check for duplicates
        if self.deduplicator and self.deduplicator.is_duplicate(recipient, message):
            logger.info(f"Duplicate message detected, skipping: {title}")
            return None
            
        if self.pb is None:
            logger.info(
                f"Skipping notification (placeholder API key): {title} - {message}"
            )
            return None
            
        try:
            push = self.pb.push_note(title, message)
            
            # Mark as sent after successful delivery
            if self.deduplicator:
                self.deduplicator.mark_as_sent(recipient, message)
                
            logger.info("Notification sent successfully")
            return push
        except Exception as e:
            logger.error(f"Failed to send notification: {e}")
            raise
