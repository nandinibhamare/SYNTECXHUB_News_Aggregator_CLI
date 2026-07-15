

import time
import requests

from utils.logger import logger


def make_request(url, headers=None, params=None,
                 timeout=15, retries=3, delay=2):
    
    

    for attempt in range(1, retries + 1):

        try:

            response = requests.get(
                url=url,
                headers=headers,
                params=params,
                timeout=timeout
            )

            response.raise_for_status()

            logger.info(
                f"Request Successful (Attempt {attempt})"
            )

            return response

        except requests.RequestException as error:

            logger.warning(
                f"Attempt {attempt} Failed : {error}"
            )

            if attempt < retries:
                time.sleep(delay)

    logger.error("Maximum retry attempts exceeded.")

    return None