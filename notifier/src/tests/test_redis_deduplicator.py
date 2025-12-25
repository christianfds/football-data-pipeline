import pytest
from unittest.mock import Mock, patch
from deduplication.redis_deduplicator import RedisDeduplicator


class TestRedisDeduplicator:
    @patch("deduplication.redis_deduplicator.redis.Redis")
    def test_init(self, mock_redis):
        deduplicator = RedisDeduplicator(ttl_seconds=3600)
        assert deduplicator.ttl_seconds == 3600
        mock_redis.assert_called_once()

    @patch("deduplication.redis_deduplicator.redis.Redis")
    def test_generate_key(self, mock_redis):
        deduplicator = RedisDeduplicator()
        key = deduplicator._generate_key("user1", "test_uuid")
        assert key == "sent:user1:test_uuid"

    @patch("deduplication.redis_deduplicator.redis.Redis")
    def test_is_duplicate_true(self, mock_redis):
        mock_client = Mock()
        mock_client.exists.return_value = True
        mock_redis.return_value = mock_client

        deduplicator = RedisDeduplicator()
        assert deduplicator.is_duplicate("user1", "test_uuid") is True

    @patch("deduplication.redis_deduplicator.redis.Redis")
    def test_is_duplicate_false(self, mock_redis):
        mock_client = Mock()
        mock_client.exists.return_value = False
        mock_redis.return_value = mock_client

        deduplicator = RedisDeduplicator()
        assert deduplicator.is_duplicate("user1", "test_uuid") is False

    @patch("deduplication.redis_deduplicator.redis.Redis")
    def test_mark_as_sent(self, mock_redis):
        mock_client = Mock()
        mock_redis.return_value = mock_client

        deduplicator = RedisDeduplicator(ttl_seconds=1800)
        deduplicator.mark_as_sent("user1", "test_uuid")

        mock_client.setex.assert_called_once()
        args = mock_client.setex.call_args[0]
        assert args[1] == 1800  # TTL
        assert args[2] == "1"  # Value
