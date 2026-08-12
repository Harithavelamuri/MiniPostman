import logging
import os


# Create logs folder if it doesn't exist
os.makedirs("logs", exist_ok=True)


# Configure logging
logging.basicConfig(
    filename="logs/mini_postman.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_request(method, url, status_code):
    logging.info(
        "Request | Method: %s | URL: %s | Status: %s",
        method,
        url,
        status_code
    )


def log_error(method, url, error):
    logging.error(
        "Request Failed | Method: %s | URL: %s | Error: %s",
        method,
        url,
        error
    )