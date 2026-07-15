

from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

from utils.logger import logger


def is_scraping_allowed(url):
    

    try:

        parsed_url = urlparse(url)

        robots_url = (
            f"{parsed_url.scheme}://"
            f"{parsed_url.netloc}/robots.txt"
        )

        robot = RobotFileParser()
        robot.set_url(robots_url)
        robot.read()

        allowed = robot.can_fetch("*", url)

        if allowed:
            logger.info(f"Scraping allowed: {url}")
        else:
            logger.warning(f"Scraping blocked by robots.txt: {url}")

        return allowed

    except Exception as error:

        logger.error(f"Robots Checker Error: {error}")

        return False