import requests
from data_models.user_model import User
from utils.logger import get_logger

logger = get_logger()

class APIUserService:
    def __init__(self, base_url: str, timeout: int):
        self.base_url = base_url
        self.timeout = timeout

    def get_user(self, user_id: int) -> User:
        url = f"{self.base_url}/users/{user_id}"
        logger.info(f"Fetching user from API: {url}")
        response = requests.get(url, timeout=self.timeout)
        response.raise_for_status()
        return User(**response.json())