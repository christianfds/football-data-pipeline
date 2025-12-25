import pytest
from unittest.mock import Mock, patch
from notifications.pushbullet_sender import PushbulletSender


class TestPushbulletSender:
    @patch("notifications.pushbullet_sender.PUSHBULLET_API_KEY", "test_key")
    @patch("notifications.pushbullet_sender.Pushbullet")
    def test_init_with_valid_key(self, mock_pushbullet):
        sender = PushbulletSender()
        assert sender.api_key == "test_key"
        mock_pushbullet.assert_called_once_with("test_key")

    @patch(
        "notifications.pushbullet_sender.PUSHBULLET_API_KEY",
        "your_pushbullet_api_key_here",
    )
    def test_init_with_placeholder_key(self):
        sender = PushbulletSender()
        assert sender.pb is None

    @patch("notifications.pushbullet_sender.PUSHBULLET_API_KEY", "test_key")
    @patch("notifications.pushbullet_sender.Pushbullet")
    def test_send_notification_success(self, mock_pushbullet):
        mock_pb = Mock()
        mock_pushbullet.return_value = mock_pb

        sender = PushbulletSender()
        result = sender.send_notification("Test Title", "Test Message")

        mock_pb.push_note.assert_called_once_with("Test Title", "Test Message")

    @patch("notifications.pushbullet_sender.PUSHBULLET_API_KEY", "test_key")
    @patch("notifications.pushbullet_sender.Pushbullet")
    def test_send_notification_with_deduplication_duplicate(self, mock_pushbullet):
        mock_deduplicator = Mock()
        mock_deduplicator.is_duplicate.return_value = True

        sender = PushbulletSender(mock_deduplicator)
        result = sender.send_notification("Test Title", "Test Message")

        assert result is None
        mock_deduplicator.is_duplicate.assert_called_once_with(
            "pushbullet", "Test Message"
        )

    @patch("notifications.pushbullet_sender.PUSHBULLET_API_KEY", "test_key")
    @patch("notifications.pushbullet_sender.Pushbullet")
    def test_send_notification_with_deduplication_success(self, mock_pushbullet):
        mock_pb = Mock()
        mock_pushbullet.return_value = mock_pb
        mock_deduplicator = Mock()
        mock_deduplicator.is_duplicate.return_value = False

        sender = PushbulletSender(mock_deduplicator)
        sender.send_notification("Test Title", "Test Message")

        mock_deduplicator.mark_as_sent.assert_called_once_with(
            "pushbullet", "Test Message"
        )

    @patch(
        "notifications.pushbullet_sender.PUSHBULLET_API_KEY",
        "your_pushbullet_api_key_here",
    )
    def test_send_notification_placeholder_key(self):
        sender = PushbulletSender()
        result = sender.send_notification("Test Title", "Test Message")
        assert result is None
