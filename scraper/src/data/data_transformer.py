# data_transformer.py
from datetime import datetime, timedelta
import logging
import uuid
from config import CHAMPIONSHIP_NAMES
from shared.match import Match

logger = logging.getLogger(__name__)


class DataTransformer:
    def __init__(self):
        self.championship_names = CHAMPIONSHIP_NAMES
        self.NAMESPACE = uuid.UUID('12345678-1234-5678-9abc-def012345678')
        logger.info("DataTransformer initialized")

    def _generate_match_id(self, match):
        key = f"{match['home_team']}-{match['away_team']}-{match['date']}-{match['championship']}"
        return str(uuid.uuid5(self.NAMESPACE, key))

    def transform_matches(self, teams, matches):
        """Filter and transform matches."""
        today = datetime.now().date()
        past_dates_str = [(today - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(4)]
        logger.info(f"Filtering matches for dates: {past_dates_str}")
        filtered_matches = []
        for match_id, match in matches.items():
            date = match['date']
            if date not in past_dates_str:
                continue

            home_team = teams[str(match['teams']['home'])]['name'] if str(match['teams']['home']) in teams else 'Unknown'
            away_team = teams[str(match['teams']['away'])]['name'] if str(match['teams']['away']) in teams else 'Unknown'
            hour = match['hour']
            score_home = match['score']['goals'].get('home', None)
            score_away = match['score']['goals'].get('away', None)
            championship_id = match['championship']['id']
            championship_phase = match['championship'].get('phase', '')
            championship_base = self.championship_names.get(championship_id, 'Unknown')
            championship = f"{championship_base} - {championship_phase}".strip(" - ")

            match_dict = {
                'home_team': home_team,
                'away_team': away_team,
                'date': date,
                'time': hour,
                'score_home': score_home,
                'score_away': score_away,
                'championship': championship
            }
            match_id = self._generate_match_id(match_dict)
            match_obj = Match(
                home_team=home_team,
                away_team=away_team,
                date=date,
                time=hour,
                score_home=score_home,
                score_away=score_away,
                championship=championship,
                id=match_id
            )
            filtered_matches.append(match_obj)
        logger.info(f"Transformed {len(filtered_matches)} matches")
        return filtered_matches