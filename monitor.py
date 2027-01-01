
import time
import requests
import subprocess
import logging

# Website health-check URL
HEALTH_URL = "http://127.0.0.1:5000/health"

# Docker container name
CONTAINER_NAME = "reliability-app"

# Monitoring settings
CHECK_INTERVAL = 10
REQUEST_TIMEOUT = 5
MAX_FAILURES = 2

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("recovery.log"),
        logging.StreamHandler()
    ]
)


def check_website():
    """Check whether the website is healthy."""

    try:
        response = requests.get(
            HEALTH_URL,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        if data.get("status") == "healthy":
            return True

        return False

    except requests.RequestException as error:
        logging.error(f"Website health check failed: {error}")
        return False

    except ValueError as error:
        logging.error(f"Invalid health response: {error}")
        return False


def restart_container():
    """Restart the Docker container."""

    try:
        logging.warning(
            f"Attempting to restart {CONTAINER_NAME}"
        )

        result = subprocess.run(
            ["docker", "restart", CONTAINER_NAME],
            capture_output=True,
            text=True,
            timeout=30,
            check=True
        )

        logging.info(
            f"Docker restart result: {result.stdout.strip()}"
        )

        return True

    except subprocess.CalledProcessError as error:
        logging.error(f"Docker restart failed: {error.stderr}")
        return False

    except (subprocess.TimeoutExpired, FileNotFoundError) as error:
        logging.error(f"Docker command error: {error}")
        return False


def verify_recovery():
    """Check whether the website recovered."""

    for attempt in range(1, 6):

        time.sleep(3)

        if check_website():
            logging.info("RECOVERY SUCCESSFUL!")
            return True

        logging.warning(
            f"Recovery verification attempt {attempt}/5 failed"
        )

    logging.error("RECOVERY FAILED!")
    return False


def monitor_website():
    """Continuously monitor website availability."""

    failure_count = 0

    logging.info("Website monitoring system started.")

    while True:

        logging.info("Checking website health...")

        if check_website():

            failure_count = 0

            logging.info("Website is HEALTHY.")

        else:

            failure_count += 1

            logging.warning(
                f"Website failure detected. "
                f"Failure count: {failure_count}"
            )

            if failure_count >= MAX_FAILURES:

                logging.error(
                    "Maximum failures reached. Starting recovery."
                )

                restart_success = restart_container()

                if restart_success:
                    verify_recovery()

                failure_count = 0

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":

    try:
        monitor_website()

    except KeyboardInterrupt:
        logging.info("Monitoring system stopped by user.")
