from data.data_parser import DataParser


class TestDataParser:
    def test_parse_matches_snapshot(self):
        """Test parsing matches from HTML snapshot."""
        # Sample HTML with VUELAND_CORE_STATE script
        html = """
        <html>
        <head></head>
        <body>
        <script id="VUELAND_CORE_STATE" type="application/json">
        {
            "general": {
                "components": {
                    "FootballDailyMatches::b32a416d1834752efd6ebf41d0b8333f": {
                        "teams": {
                            "1": {"name": "Flamengo"},
                            "2": {"name": "Palmeiras"}
                        },
                        "matches": [
                            {
                                "home_team_id": 1,
                                "away_team_id": 2,
                                "date": "2025-12-23",
                                "time": "18:00",
                                "score_home": 1,
                                "score_away": 2,
                                "championship": "Brasileirão"
                            }
                        ]
                    }
                }
            }
        }
        </script>
        </body>
        </html>
        """

        parser = DataParser()
        teams, matches = parser.parse_matches(html)

        # Expected snapshot
        expected_teams = {"1": {"name": "Flamengo"}, "2": {"name": "Palmeiras"}}
        expected_matches = [
            {
                "home_team_id": 1,
                "away_team_id": 2,
                "date": "2025-12-23",
                "time": "18:00",
                "score_home": 1,
                "score_away": 2,
                "championship": "Brasileirão",
            }
        ]

        assert teams == expected_teams
        assert matches == expected_matches
