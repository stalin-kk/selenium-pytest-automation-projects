from utils.logger import get_logger

logger = get_logger("test_sample")

def test_browser_launch_and_logging(driver):
    logger.info("Starting test_browser_launch_and_logging")
    driver.get("https://the-internet.herokuapp.com/")
    logger.info(f"Opened URL: {driver.current_url} | Title: {driver.title}")
    assert "The Internet" in driver.title
    logger.info("Assertion passed successfully")