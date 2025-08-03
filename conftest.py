import pytest
from utils.config_loader import load_config
from utils.driver_factory import get_driver
from services.api_user_service import APIUserService

@pytest.fixture(scope="session")
def config():
    return load_config()

@pytest.fixture(scope="session")
def api_user_service(config):
    return APIUserService(config["base_url"], config["timeout"])

@pytest.fixture
def browser(config):
    driver = get_driver(config["browser"])
    yield driver
    driver.quit()