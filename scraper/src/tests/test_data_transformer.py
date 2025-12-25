from data.data_transformer import DataTransformer


class TestDataTransformer:
    def test_transform_matches_snapshot(self):
        """Test transforming matches snapshot."""
        # Sample parsed data matching the actual structure
        teams = {"1": {"name": "Flamengo"}, "2": {"name": "Palmeiras"}}
        matches = {
            "match1": {
                "teams": {"home": 1, "away": 2},
                "date": "2025-12-23",
                "hour": "18:00",
                "score": {"goals": {"home": 1, "away": 2}},
                "championship": {"id": 32, "phase": "Final"},
            }
        }

        transformer = DataTransformer()
        transformed_matches = transformer.transform_matches(teams, matches)

        # Expected snapshot - should have 1 match
        assert len(transformed_matches) == 1
        match = transformed_matches[0]
        assert match.home_team == "Flamengo"
        assert match.away_team == "Palmeiras"
        assert match.date == "2025-12-23"
        assert match.time == "18:00"
        assert match.score_home == 1
        assert match.score_away == 2
        assert match.championship == "Copa do Brasil - Final"
        # ID is generated UUID
        assert isinstance(match.id, str)
        assert len(match.id) == 36
