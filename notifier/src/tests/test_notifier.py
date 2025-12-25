import pytest
from unittest.mock import Mock
from notifier import NotifierOrchestrator


class TestNotifierOrchestrator:
    def test_init(self):
        mock_consumer = Mock()
        mock_sender = Mock()

        orchestrator = NotifierOrchestrator(mock_consumer, mock_sender)

        assert orchestrator.rabbitmq_consumer == mock_consumer
        assert orchestrator.pushbullet_sender == mock_sender

    def test_handle_match_message_success(self):
        mock_consumer = Mock()
        mock_sender = Mock()
        orchestrator = NotifierOrchestrator(mock_consumer, mock_sender)

        match_data = {
            "home_team": "Team A",
            "away_team": "Team B",
            "date": "2024-01-01",
            "time": "20:00",
            "score_home": 2,
            "score_away": 1,
            "championship": "Premier League",
            "id": "match123",
        }

        orchestrator.handle_match_message(match_data)

        mock_sender.send_notification.assert_called_once()
        args = mock_sender.send_notification.call_args[0]
        assert args[0] == "Football Match Update"  # title
        assert "Team A vs Team B" in args[1]  # message content

    def test_handle_match_message_invalid_data(self):
        mock_consumer = Mock()
        mock_sender = Mock()
        orchestrator = NotifierOrchestrator(mock_consumer, mock_sender)

        invalid_data = {"invalid": "data"}

        # Should not raise exception, just log error
        orchestrator.handle_match_message(invalid_data)

        mock_sender.send_notification.assert_not_called()

    def test_run_keyboard_interrupt(self):
        mock_consumer = Mock()
        mock_consumer.start_consuming.side_effect = KeyboardInterrupt()
        mock_sender = Mock()

        orchestrator = NotifierOrchestrator(mock_consumer, mock_sender)
        orchestrator.run()

        mock_consumer.connect.assert_called_once()
        mock_consumer.close.assert_called_once()
