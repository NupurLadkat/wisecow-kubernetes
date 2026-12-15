
import urllib.request
import urllib.error
import logging
import sys
import ssl
import os
from datetime import datetime

# Application URL
APP_URL = sys.argv[1] if len(sys.argv) > 1 else "https://wisecow.test"

# Optional local CA certificate path
CA_CERT = os.getenv("WISECOW_CA_CERT")

# Configure logging
logging.basicConfig(
    filename="application_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def check_application():
    print("\n===== APPLICATION HEALTH CHECK =====")
    print("Time:", datetime.now())
    print("Application:", APP_URL)

    try:
        # Verify HTTPS certificate
        ssl_context = ssl.create_default_context(
            cafile=CA_CERT if CA_CERT else None
        )

        request = urllib.request.Request(APP_URL, method="GET")

        with urllib.request.urlopen(
            request,
            timeout=10,
            context=ssl_context
        ) as response:

            status_code = response.status

            if 200 <= status_code < 300:
                message = f"UP - HTTP Status Code: {status_code}"
                print(message)
                logging.info(message)
            else:
                message = f"DOWN - HTTP Status Code: {status_code}"
                print(message)
                logging.error(message)

    except urllib.error.HTTPError as error:
        message = f"DOWN - HTTP Status Code: {error.code}"
        print(message)
        logging.error(message)

    except Exception as error:
        message = f"DOWN - Application unavailable: {error}"
        print(message)
        logging.error(message)


if __name__ == "__main__":
    check_application()
