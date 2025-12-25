# data_parser.py
import json
import logging
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


class DataParser:
    def __init__(self):
        logger.info("DataParser initialized")

    def parse_matches(self, html):
        """Parse matches from HTML."""
        logger.info("Parsing matches from HTML")
        soup = BeautifulSoup(html, 'html.parser')
        script = soup.find('script', id='VUELAND_CORE_STATE')
        if not script:
            logger.error("VUELAND_CORE_STATE script not found")
            raise ValueError("VUELAND_CORE_STATE script not found")
        data = json.loads(script.string)
        components = data['general']['components']
        component = None
        for key, comp in components.items():
            if 'teams' in comp and 'matches' in comp:
                component = comp
                logger.info(f"Found component with key: {key}")
                break
        if not component:
            logger.error("FootballDailyMatches component not found")
            raise ValueError("FootballDailyMatches component not found")
        teams = component['teams']
        matches = component['matches']
        logger.info(f"Parsed {len(matches)} matches and {len(teams)} teams")
        return teams, matches