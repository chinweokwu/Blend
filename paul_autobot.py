import sys
import json
import time
import random
import glob
import os
import logging
import atexit
import threading
import queue
import traceback
from datetime import datetime
from io import BytesIO
from PIL import Image
import pytesseract
import base64
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from flask import Flask, request, jsonify
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import (
    TimeoutException,
    ElementNotInteractableException,
    NoSuchElementException,
    WebDriverException,
    StaleElementReferenceException,
)
from concurrent.futures import ThreadPoolExecutor, as_completed

app = Flask(__name__)

# Environment variable
env = "TEST"  # Switch to "PRODUCTION" as needed

# Configuration based on environment
CONFIG = {
    "TEST": {
        "CHROME_DRIVER_PATH": r"C:\Ems-login\chromedriver.exe",
        "OUTPUT_FOLDER": "output",
        "GET_API_URL": "https://1025-sa.teleows.com/adc-intg/api/rest/v1/Quick_Automation/Quick_Automation/quick_auto_get_site_outage_topography/NewlyCreated",
        "API_URL": "https://1025-sa.teleows.com/adc-intg/api/rest/v1/Quick_Automation/Quick_Automation/quick_auto_update_site_topology/update_site_topology",
        "API_ACCESS_ID": "1025|pLqVddlVlhzQ0RBVILGm",
        "API_SECRET_KEY": "]S6gkLcTy[xK,@3*wKK]vvfkl+w,1*K?^$NEws3u",
        "CREDENTIALS": {
            "username": "huyimeo",
            "password": "Administrator@123*",
            "url": "https://10.125.151.42:31943",
            "topology_url": "https://10.125.151.42:31943/nmsnetworkmgrwebsite/v1/webswing/indexforwebswing.html#page=QWN0aW9uJTNEY29tLmh1YXdlaS51MjAwMC51bml0ZWRtZ3IudG9wby5hY3Rpb24uRG9XZWJUb3BvQWN0aW9u",
        },
    },
    "PRODUCTION": {
        "CHROME_DRIVER_PATH": r"C:\Ems-login\chromedriver.exe",
        "OUTPUT_FOLDER": "output",
        "GET_API_URL": "https://prod-sa.teleows.com/adc-intg/api/rest/v1/Quick_Automation/Quick_Automation/quick_auto_get_site_outage_topography/NewlyCreated",
        "API_URL": "https://prod-sa.teleows.com/adc-intg/api/rest/v1/Quick_Automation/Quick_Automation/quick_auto_update_site_topology/update_site_topology",
        "API_ACCESS_ID": "1025|pLqVddlVlhzQ0RBVILGm",
        "API_SECRET_KEY": "]S6gkLcTy[xK,@3*wKK]vvfkl+w,1*K?^$NEws3u",
        "CREDENTIALS": {
            "username": "huyimeo",
            "password": "Administrator@123*",
            "url": "https://10.125.151.42:31943",
            "topology_url": "https://prod-url:31943/nmsnetworkmgrwebsite/v1/webswing/indexforwebswing.html#page=QWN0aW9uJTNEY29tLmh1YXdlaS51MjAwMC51bml0ZWRtZ3IudG9wby5hY3Rpb24uRG9XZWJUb3BvQWN0aW9u",
        },
    },
}

# Select configuration based on env
CURRENT_CONFIG = CONFIG.get(env, CONFIG["TEST"])
CHROME_DRIVER_PATH = CURRENT_CONFIG["CHROME_DRIVER_PATH"]
OUTPUT_FOLDER = CURRENT_CONFIG["OUTPUT_FOLDER"]
GET_API_URL = CURRENT_CONFIG["GET_API_URL"]
API_URL = CURRENT_CONFIG["API_URL"]
API_ACCESS_ID = CURRENT_CONFIG["API_ACCESS_ID"]
API_SECRET_KEY = CURRENT_CONFIG["API_SECRET_KEY"]
CREDENTIALS = CURRENT_CONFIG["CREDENTIALS"]
API_LOG_FILE = os.path.join(OUTPUT_FOLDER, "api_log.json")

# Other constants
SCREENSHOT_DELAY = 0.1
MAX_RETRIES = 1
RETRY_DELAY = 1
SESSION_CHECK_INTERVAL = 20
MAX_CONCURRENT_POSTS = 30
SITE_PROCESS_TIMEOUT = 20
NAVIGATION_RETRIES = 3
BATCH_SIZE = 20
MAX_QUEUE_SIZE = 200
MAX_TABS = 3  # Maximum tabs, used if sites > 10
DRIVER_LOCK = threading.Lock()  # Thread safety for driver
QUEUE_LOCK = threading.Lock()  # Thread safety for queue and processed_site_ids

# Predefined failed image
failedbase64 = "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"
FailedName = "site_not_Found_on_EMS"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("site_screenshot.log"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)

# Global WebDriver and queues
driver = None
wait = None
long_wait = None
request_count = 0
site_id_queue = queue.Queue()
post_queue = queue.Queue()
processed_site_ids = set()  # Track processed site_id-order_id pairs
tab_handles = []  # Store window handles for tabs

# Configure requests session with retry and connection pool
session = requests.Session()
retries = Retry(total=3, backoff_factor=0.5, status_forcelist=[500, 502, 503, 504])
adapter = HTTPAdapter(max_retries=retries, pool_connections=10, pool_maxsize=10)
session.mount('https://', adapter)

# Tesseract configuration
if getattr(sys, "frozen", False):
    tesseract_path = sys._MEIPASS + "\\tesseract.exe"
else:
    tesseract_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

pytesseract.pytesseract.tesseract_cmd = tesseract_path
pytesseract.image_to_string(Image.new("L", (1, 1)))  # Warm-up call

def setup_driver():
    """Configure and return Chrome WebDriver with optimized settings."""
    try:
        chrome_options = Options()
        chrome_options.add_argument("--ignore-certificate-errors")
        chrome_options.add_argument(
            "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.5563.65 Safari/537.36"
        )
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("useAutomationExtension", False)
        if env == "PRODUCTION":
            chrome_options.add_argument("--headless")
        service = Service(executable_path=CHROME_DRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(5)
        driver.set_page_load_timeout(30)
        logger.info("Chrome WebDriver initialized successfully")
        return driver
    except Exception as e:
        logger.error(f"Failed to set up WebDriver: {str(e)}, stack trace: {traceback.format_exc()}")
        raise

def save_screenshot(driver, element=None, output_folder=OUTPUT_FOLDER, prefix="screenshot", as_base64=False, site_id=""):
    """Captures and saves screenshot of either an element or entire page as either PNG file or Base64 string."""
    for attempt in range(MAX_RETRIES + 1):
        try:
            if element:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
                time.sleep(SCREENSHOT_DELAY)
                if not element.is_displayed():
                    logger.error(f"Element not displayed for site {site_id}, attempt {attempt + 1}")
                    if attempt < MAX_RETRIES:
                        time.sleep(RETRY_DELAY)
                        continue
                    return None
                screenshot_data = element.screenshot_as_png
            else:
                screenshot_data = driver.get_screenshot_as_png()

            if not screenshot_data:
                logger.error(f"Empty screenshot data for site {site_id}, attempt {attempt + 1}")
                if attempt < MAX_RETRIES:
                    time.sleep(RETRY_DELAY)
                    continue
                return None

            if as_base64:
                return base64.b64encode(screenshot_data).decode("utf-8")
            else:
                try:
                    os.makedirs(output_folder, exist_ok=True)
                except OSError as e:
                    logger.error(f"Failed to create output folder {output_folder} for site {site_id}: {str(e)}, attempt {attempt + 1}")
                    if attempt < MAX_RETRIES:
                        time.sleep(RETRY_DELAY)
                        continue
                    return None

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{prefix}_{site_id}_{timestamp}.png"
                filepath = os.path.join(output_folder, filename)

                try:
                    with open(filepath, "wb") as f:
                        f.write(screenshot_data)
                    logger.info(f"Screenshot saved: {filepath}")
                    return filepath
                except Exception as e:
                    logger.error(f"Failed to write screenshot to {filepath} for site {site_id}: {str(e)}, attempt {attempt + 1}")
                    if attempt < MAX_RETRIES:
                        time.sleep(RETRY_DELAY)
                        continue
                    return None
        except Exception as e:
            logger.error(f"Failed to capture screenshot for site {site_id}: {str(e)}, attempt {attempt + 1}, stack trace: {traceback.format_exc()}")
            if attempt < MAX_RETRIES:
                time.sleep(RETRY_DELAY)
                continue
            return None
    logger.error(f"All {MAX_RETRIES + 1} attempts failed to capture screenshot for site {site_id}")
    return None

def handle_captcha(driver, wait):
    """Solve CAPTCHA quickly with JavaScript."""
    start_time = time.time()
    try:
        short_wait = WebDriverWait(driver, 1)
        captcha_element = short_wait.until(
            EC.visibility_of_element_located((By.ID, "verificationImg"))
        )
        time.sleep(0.5)
        img_url = driver.execute_script("return arguments[0].src;", captcha_element)
        img_data = session.get(img_url, timeout=2).content
        img = Image.open(BytesIO(img_data)).convert("L")
        img = img.point(lambda x: 0 if x < 128 else 255)
        captcha_text = pytesseract.image_to_string(
            img, config="--psm 8 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        ).strip()
        captcha_text = "".join(e for e in captcha_text if e.isalnum())
        for _ in range(2):
            if len(captcha_text) == 4:
                break
            time.sleep(0.2)
            img_url = driver.execute_script("return arguments[0].src;", captcha_element)
            img_data = session.get(img_url, timeout=2).content
            img = Image.open(BytesIO(img_data)).convert("L")
            img = img.point(lambda x: 0 if x < 128 else 255)
            captcha_text = pytesseract.image_to_string(
                img, config="--psm 8 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            ).strip()
            captcha_text = "".join(e for e in captcha_text if e.isalnum())
        logger.info(f"CAPTCHA Text: {captcha_text}")
        driver.execute_script(
            "document.getElementById('verificationCode').value = arguments[0];",
            captcha_text
        )
        logger.info(f"CAPTCHA processing took {time.time() - start_time:.2f}s")
        return True
    except (NoSuchElementException, TimeoutException):
        logger.info("No CAPTCHA detected")
        return False
    except Exception as e:
        logger.error(f"CAPTCHA processing error: {str(e)}")
        return False

def login(driver, wait):
    """Handle the login process."""
    try:
        driver.get(CREDENTIALS["url"])
        wait.until(EC.visibility_of_element_located((By.ID, "username")))
        username_field = driver.find_element(By.ID, "username")
        username_field.clear()
        for char in CREDENTIALS["username"]:
            username_field.send_keys(char)
            time.sleep(random.uniform(0.1, 0.3))
        password_field = driver.find_element(By.ID, "value")
        password_field.clear()
        for char in CREDENTIALS["password"]:
            password_field.send_keys(char)
            time.sleep(random.uniform(0.1, 0.3))
        handle_captcha(driver, wait)
        driver.find_element(By.ID, "btn_outerverify").click()
        wait.until(EC.element_to_be_clickable((By.ID, "login_warn_confirm"))).click()
        logger.info("Login successful")
        return True
    except Exception as e:
        logger.error(f"Login failed: {str(e)}, stack trace: {traceback.format_exc()}")
        error_screenshot = save_screenshot(driver, prefix="login_error", as_base64=True)
        if error_screenshot:
            logger.error(f"Base64 error screenshot for login failure: {error_screenshot[:100]}... (truncated)")
        else:
            logger.error("Failed to capture base64 error screenshot for login")
        return False

def check_session(driver, wait):
    """Check if session is still valid; re-login if needed."""
    try:
        driver.find_element(By.ID, "topo-main-search-input")
        logger.info("Session is valid")
        return True
    except NoSuchElementException:
        logger.warning("Session may have expired, attempting refresh and re-login")
        try:
            driver.refresh()
            time.sleep(1)
            driver.find_element(By.ID, "topo-main-search-input")
            logger.info("Session refreshed successfully")
            return True
        except NoSuchElementException:
            logger.warning("Refresh failed, attempting full re-login")
            driver.switch_to.default_content()
            if login(driver, wait):
                return navigate_to_topology(driver, wait)
            return False

def save_api_payload(payload, response_data, output_folder=OUTPUT_FOLDER):
    """Save the payload sent to the API and the response to a JSON file."""
    try:
        os.makedirs(output_folder, exist_ok=True)
    except OSError as e:
        logger.error(f"Failed to create output folder {output_folder}: {str(e)}")
        return
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_entry = {
            "timestamp": timestamp,
            "payload": payload,
            "response": response_data
        }
        try:
            with open(API_LOG_FILE, 'r') as f:
                existing_logs = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            existing_logs = []
        existing_logs.append(log_entry)
        with open(API_LOG_FILE, 'w') as f:
            json.dump(existing_logs, f, indent=2)
        logger.info(f"API payload and response saved to: {API_LOG_FILE}")
    except Exception as e:
        logger.error(f"Failed to save API payload and response: {str(e)}")

def send_to_api(site_topology, site_id, order_id):
    """Send the Base64 topology image to the API endpoint with Basic Authentication."""
    try:
        order_id_last_part = order_id.split('-')[-1]
        topology_name = f"{site_id}-{order_id_last_part}" if site_topology != failedbase64 else FailedName
        credentials_str = f"{API_ACCESS_ID}:{API_SECRET_KEY}"
        encoded_credentials = base64.b64encode(credentials_str.encode()).decode()
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Basic {encoded_credentials}"
        }
        payload = {
            "site_id": site_id,
            "order_id": order_id,
            "site_topology": {
                "base64": site_topology,
                "name": topology_name
            }
        }
        payload_str = json.dumps(payload, separators=(',', ':'))
        logger.info(f"Exact JSON payload sent to OWS API for site {site_id} with order {order_id}: {payload_str}")
        logger.info(f"Sending payload to {API_URL} for site {site_id} with order {order_id}")
        response = session.post(API_URL, json=payload, headers=headers, timeout=5)
        response_data = {
            "status_code": response.status_code,
            "body": response.text,
            "headers": dict(response.headers)
        }
        logger.info(f"Received response for site {site_id} with order {order_id}: Status {response.status_code}")
        response.raise_for_status()
        save_api_payload(payload, response_data)
        return True
    except requests.RequestException as e:
        response_data = {
            "status_code": getattr(e.response, "status_code", None),
            "body": str(e) if not hasattr(e.response, "text") else e.response.text,
            "headers": dict(e.response.headers) if hasattr(e.response, "headers") else {},
            "error_type": type(e).__name__,
            "error_details": str(e),
            "stack_trace": traceback.format_exc()
        }
        logger.error(f"Failed to send POST request for site {site_id} with order {order_id}: "
                     f"Type: {response_data['error_type']}, "
                     f"Details: {response_data['error_details']}, "
                     f"Status: {response_data['status_code']}, "
                     f"Body: {response_data['body']}, "
                     f"Headers: {response_data['headers']}, "
                     f"Stack Trace: {response_data['stack_trace']}")
        save_api_payload(payload, response_data)
        return False

def fetch_site_ids_from_api():
    """Fetch array of {order_id, site_id} objects from OWS API via GET request."""
    try:
        credentials_str = f"{API_ACCESS_ID}:{API_SECRET_KEY}"
        encoded_credentials = base64.b64encode(credentials_str.encode()).decode()
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Basic {encoded_credentials}"
        }
        logger.info(f"Sending GET request to {GET_API_URL}")
        start_time = time.time()
        response = session.post(GET_API_URL, headers=headers, timeout=5)
        logger.info(f"GET request took {time.time() - start_time:.2f} seconds")
        response_data = {
            "status_code": response.status_code,
            "body": response.text
        }
        logger.info(f"Received GET response: Status {response.status_code}, Body: {response.text}")
        response.raise_for_status()
        try:
            data = response.json()
            if not isinstance(data, dict) or "result" not in data or not isinstance(data["result"], list):
                logger.error(f"Invalid response format: Expected dict with 'result' array, got {type(data)}")
                return []
            return data["result"]
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse GET response as JSON: {str(e)}")
            return []
    except requests.RequestException as e:
        response_data = {
            "status_code": getattr(e.response, "status_code", None),
            "body": str(e)
        }
        logger.error(f"Failed to send GET request: {str(e)}")
        save_api_payload({}, response_data)
        return []

def navigate_to_topology(driver, wait):
    """Navigate to the topology page and switch to the iframe with retry logic."""
    try:
        logger.info("Navigating to topology page...")
        driver.get(CREDENTIALS['topology_url'])
        for attempt in range(NAVIGATION_RETRIES):
            try:
                logger.info(f"Attempt {attempt + 1} to locate and switch to iframe")
                iframe = wait.until(EC.presence_of_element_located(
                    (By.XPATH, '//iframe[contains(@src, "/eviewwebsite/index.html") and contains(@src, "topowebsite")]')
                ))
                driver.switch_to.frame(iframe)
                logger.info("Successfully switched to iframe")
                driver.find_element(By.ID, "topo-main-search-input")
                logger.info("Successfully navigated to topology page and switched to iframe")
                return True
            except (StaleElementReferenceException, NoSuchElementException) as e:
                logger.warning(f"Stale element or element not found in attempt {attempt + 1}: {str(e)}")
                if attempt < NAVIGATION_RETRIES - 1:
                    time.sleep(RETRY_DELAY)
                    driver.switch_to.default_content()
                    continue
                logger.error(f"Failed to navigate to topology page after {NAVIGATION_RETRIES} attempts: {str(e)}, stack trace: {traceback.format_exc()}")
                error_screenshot = save_screenshot(driver, prefix="topology_error", as_base64=True)
                if error_screenshot:
                    logger.error(f"Base64 error screenshot for topology navigation failure: {error_screenshot[:100]}... (truncated)")
                else:
                    logger.error("Failed to capture base64 error screenshot for topology navigation")
                return False
    except Exception as e:
        logger.error(f"Failed to navigate to topology page: {str(e)}, stack trace: {traceback.format_exc()}")
        error_screenshot = save_screenshot(driver, prefix="topology_error", as_base64=True)
        if error_screenshot:
            logger.error(f"Base64 error screenshot for topology navigation failure: {error_screenshot[:100]}... (truncated)")
        else:
            logger.error("Failed to capture base64 error screenshot for topology navigation")
        return False

def capture_topology(driver, single_wait, site_ids_to_process, order_ids, window_handle):
    """Capture screenshots for multiple site IDs with corresponding order IDs in a specific tab."""
    global request_count
    results = []
    successful = 0
    failed = 0
    site_wait = WebDriverWait(driver, SITE_PROCESS_TIMEOUT)
    
    try:
        with DRIVER_LOCK:
            driver.switch_to.window(window_handle)
        try:
            driver.find_element(By.ID, "topo-main-search-input")
        except NoSuchElementException:
            logger.info(f"Not in topology iframe for tab {window_handle}, navigating...")
            if not navigate_to_topology(driver, single_wait):
                logger.error(f"Failed to navigate to topology page in tab {window_handle}")
                return results
        
        for index, (site_id, order_id) in enumerate(zip(site_ids_to_process, order_ids), 1):
            with DRIVER_LOCK:
                request_count += 1
            start_time = time.time()
            site_order_key = f"{site_id}-{order_id}"
            
            logger.info(f"[Tab {window_handle}][{index}/{len(site_ids_to_process)}] Processing site: {site_id} with order: {order_id}")
            screenshot_base64 = None
            try:
                with DRIVER_LOCK:
                    driver.switch_to.window(window_handle)
                    if request_count % SESSION_CHECK_INTERVAL == 0 or not check_session(driver, site_wait):
                        if not check_session(driver, site_wait):
                            logger.error(f"Session check failed in tab {window_handle}")
                            results.append((site_id, order_id, "Failed: Session expired", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), None))
                            failed += 1
                            continue
                
                search_field = site_wait.until(EC.visibility_of_element_located((By.ID, 'topo-main-search-input')))
                search_field.clear()
                driver.execute_script("arguments[0].value = '';", search_field)
                time.sleep(0.1)
                if search_field.get_attribute("value"):
                    logger.warning(f"Search field not cleared in tab {window_handle}, retrying")
                    search_field.send_keys(Keys.CONTROL + "a")
                    search_field.send_keys(Keys.DELETE)
                    driver.execute_script("arguments[0].value = '';", search_field)
                    time.sleep(0.1)
                logger.info(f"Search field cleared for site {site_id} in tab {window_handle}")
                search_field.send_keys(site_id)
                search_field.send_keys(Keys.RETURN)
                
                try:
                    site_span = WebDriverWait(driver, 2).until(EC.element_to_be_clickable(
                        (By.XPATH, f'//span[@class="topo-text-ellipsis" and contains(text(), "{site_id}")]')
                    ))
                except TimeoutException:
                    try:
                        no_results = driver.find_element(By.XPATH, "//*[contains(text(), 'No results found') or contains(text(), 'No matching records')]")
                        logger.info(f"No results found for site {site_id}: {no_results.text}")
                        failed_payload = {
                            "site_id": site_id,
                            "order_id": order_id,
                            "site_topology": {
                                "base64": failedbase64,
                                "name": FailedName
                            }
                        }
                        payload_str = json.dumps(failed_payload, separators=(',', ':'))
                        logger.info(f"Exact JSON payload queued for OWS API for site {site_id} with order {order_id} (no results): {payload_str}")
                        with QUEUE_LOCK:
                            results.append((site_id, order_id, "Failed: No results found", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), failedbase64))
                            failed += 1
                            processed_site_ids.add(site_order_key)
                            post_queue.put(failed_payload)
                        logger.info(f"Queued failed payload for site {site_id} with order {order_id}: {FailedName}")
                        continue
                    except NoSuchElementException:
                        logger.info(f"No results found for site {site_id}, no specific message detected")
                        failed_payload = {
                            "site_id": site_id,
                            "order_id": order_id,
                            "site_topology": {
                                "base64": failedbase64,
                                "name": FailedName
                            }
                        }
                        payload_str = json.dumps(failed_payload, separators=(',', ':'))
                        logger.info(f"Exact JSON payload queued for OWS API for site {site_id} with order {order_id} (no results, no message): {payload_str}")
                        with QUEUE_LOCK:
                            results.append((site_id, order_id, "Failed: No results found", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), failedbase64))
                            failed += 1
                            processed_site_ids.add(site_order_key)
                            post_queue.put(failed_payload)
                        logger.info(f"Queued failed payload for site {site_id} with order {order_id}: {FailedName}")
                        continue
                
                site_span.click()
                
                container = site_wait.until(EC.visibility_of_element_located((By.ID, 'topo-network-container')))
                canvas_wrapper = container.find_element(By.XPATH, './/div[canvas]')
                if not canvas_wrapper.is_displayed():
                    logger.error(f"Canvas wrapper not displayed for site {site_id}")
                    raise Exception("Canvas wrapper not visible")
                
                try:
                    close_right_panel = driver.find_element(By.XPATH, "//div[contains(@class, 'topo-common-panel-close-vertical-right')]")
                    if close_right_panel.is_displayed() and close_right_panel.is_enabled():
                        close_right_panel.click()
                        logger.info(f"Closed right panel for site {site_id}")
                except (NoSuchElementException, ElementNotInteractableException):
                    logger.info(f"No right panel to close for site {site_id}")
                
                try:
                    close_left_panel = driver.find_element(By.XPATH, "//div[contains(@class, 'topo-common-panel-close-vertical')]")
                    if close_left_panel.is_displayed() and close_left_panel.is_enabled():
                        close_left_panel.click()
                        logger.info(f"Closed left panel for site {site_id}")
                except (NoSuchElementException, ElementNotInteractableException):
                    logger.info(f"No left panel to close for site {site_id}")
                
                zoom_button = site_wait.until(EC.element_to_be_clickable((By.ID, "NETWORK_FIT_ZOOM")))
                zoom_button.click()
                logger.info(f"Zoomed to fit topology for site {site_id}")
                
                time.sleep(SCREENSHOT_DELAY)
                
                screenshot_base64 = save_screenshot(
                    driver,
                    element=canvas_wrapper,
                    prefix="topology",
                    as_base64=True,
                    site_id=site_id
                )
                
                if screenshot_base64:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"topology_{site_id}_{timestamp}.txt"
                    filepath = os.path.join(OUTPUT_FOLDER, filename)
                    with open(filepath, "w") as f:
                        f.write(screenshot_base64)
                    logger.info(f"Base64 screenshot saved to: {filepath}")
                    order_id_last_part = order_id.split('-')[-1]
                    topology_name = f"{site_id}-{order_id_last_part}"
                    success_payload = {
                        "site_id": site_id,
                        "order_id": order_id,
                        "site_topology": {
                            "base64": screenshot_base64,
                            "name": topology_name
                        }
                    }
                    payload_str = json.dumps(success_payload, separators=(',', ':'))
                    logger.info(f"Exact JSON payload queued for OWS API for site {site_id} with order {order_id} (success): {payload_str}")
                    with QUEUE_LOCK:
                        post_queue.put(success_payload)
                        processed_site_ids.add(site_order_key)
                    successful += 1
                    status = "Success"
                else:
                    logger.error(f"Failed to capture screenshot for site {site_id} in tab {window_handle}")
                    error_screenshot = save_screenshot(driver, prefix="error", site_id=site_id, as_base64=True)
                    if error_screenshot:
                        logger.error(f"Base64 error screenshot for site {site_id}: {error_screenshot[:100]}... (truncated)")
                    else:
                        logger.error(f"Failed to capture base64 error screenshot for site {site_id}")
                    status = f"Failed: Screenshot capture failed"
                    screenshot_base64 = None
                    with QUEUE_LOCK:
                        processed_site_ids.add(site_order_key)
                
                results.append((site_id, order_id, status, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), screenshot_base64))
                logger.info(f"Tab {window_handle} Site {site_id} with order {order_id}: {status} (took {time.time() - start_time:.2f}s)")
                
            except Exception as e:
                logger.error(f"Failed for site {site_id} in tab {window_handle}: {str(e)}, stack trace: {traceback.format_exc()}")
                error_screenshot = save_screenshot(driver, prefix="error", site_id=site_id, as_base64=True)
                if error_screenshot:
                    logger.error(f"Base64 error screenshot for site {site_id}: {error_screenshot[:100]}... (truncated)")
                else:
                    logger.error(f"Failed to capture base64 error screenshot for site {site_id}")
                failed += 1
                status = f"Failed: {str(e)}"
                screenshot_base64 = None
                with QUEUE_LOCK:
                    processed_site_ids.add(site_order_key)
                results.append((site_id, order_id, status, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), screenshot_base64))
                
            # Mid-site cleanup
            try:
                with DRIVER_LOCK:
                    driver.switch_to.window(window_handle)
                    search_field = driver.find_element(By.ID, 'topo-main-search-input')
                    search_field.clear()
                    driver.execute_script("arguments[0].value = '';", search_field)
            except Exception:
                pass
        
        clean_output_folder()
    
    except Exception as e:
        logger.error(f"Topology processing failed in tab {window_handle}: {str(e)}, stack trace: {traceback.format_exc()}")
        error_screenshot = save_screenshot(driver, site_id=site_id, prefix="error", as_base64=True)
        if error_screenshot:
            logger.error(f"Base64 error screenshot for topology processing: {error_screenshot[:100]}... (truncated)")
        else:
            logger.error("Failed to capture base64 error screenshot for topology processing")
        failed += 1
        results.append((site_id, order_id, f"Failed: {str(e)}", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), None))
    
    logger.info(f"Tab {window_handle} complete. Successful: {successful}, Failed: {failed}, Total: {len(site_ids_to_process)}")
    return results

def clean_output_folder(output_folder=OUTPUT_FOLDER, max_files=1000):
    """Remove old files in the output folder to manage disk space."""
    try:
        files = sorted(glob.glob(os.path.join(output_folder, "*.png")), key=os.path.getmtime)
        if len(files) > max_files:
            for file in files[:-max_files]:
                os.remove(file)
                logger.info(f"Deleted old file: {file}")
    except Exception as e:
        logger.error(f"Error cleaning output folder: {str(e)}")

def save_results(results, output_folder=OUTPUT_FOLDER):
    """Save processing results to a JSON file."""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(output_folder, f"results_{timestamp}.json")
        formatted_results = [
            {
                "site_id": site_id,
                "order_id": order_id,
                "status": status,
                "timestamp": timestamp,
                "screenshot_base64": screenshot_base64
            }
            for site_id, order_id, status, timestamp, screenshot_base64 in results
        ]
        with open(filepath, "w") as f:
            json.dump(formatted_results, f, indent=2)
        logger.info(f"Results saved to: {filepath}")
    except Exception as e:
        logger.error(f"Error saving results: {str(e)}")

def process_post_queue():
    """Background thread to process POST queue and send API requests concurrently."""
    def send_batch(payloads):
        logger.info(f"Dequeued {len(payloads)} payloads for processing")
        with ThreadPoolExecutor(max_workers=MAX_CONCURRENT_POSTS) as executor:
            future_to_payload = {
                executor.submit(send_to_api, p["site_topology"]["base64"], p["site_id"], p["order_id"]): p
                for p in payloads
            }
            results = []
            for future in as_completed(future_to_payload):
                payload = future_to_payload[future]
                site_id = payload["site_id"]
                order_id = payload["order_id"]
                success = future.result()
                results.append((site_id, order_id, "Success" if success else "Failed: Could not send to API", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), payload["site_topology"]["base64"]))
            return results

    while True:
        try:
            payloads = []
            with QUEUE_LOCK:
                while not post_queue.empty():
                    payloads.append(post_queue.get())
            if payloads:
                logger.info(f"Processing {len(payloads)} POST requests from queue")
                results = send_batch(payloads)
                site_order_pairs = [(p["site_id"], p["order_id"]) for p in payloads]
                logger.info(f"Sent payloads for site IDs and order IDs: {site_order_pairs}")
                save_results(results)
                for site_id, order_id, status, timestamp, _ in results:
                    logger.info(f"Site {site_id} with order {order_id}: {status}")
                time.sleep(0.5)
            time.sleep(1)
        except Exception as e:
            logger.error(f"Error in POST queue processing: {str(e)}, stack trace: {traceback.format_exc()}")
            error_screenshot = save_screenshot(driver, prefix="post_queue_error", as_base64=True)
            if error_screenshot:
                logger.error(f"Base64 error screenshot for post queue processing: {error_screenshot[:100]}... (truncated)")
            else:
                logger.error("Failed to capture base64 error screenshot for post queue processing")

def process_queue():
    """Background thread to fetch site IDs from OWS API every minute, queue them, and process screenshots in tabs."""
    while True:
        start_time = time.time()
        try:
            logger.info(f"Starting queue iteration, site_id_queue size: {site_id_queue.qsize()}")
            items = fetch_site_ids_from_api()
            logger.info(f"Fetched {len(items)} items from API")
            items_to_process = []
            
            with QUEUE_LOCK:
                for item in items:
                    order_id = item.get('order_id')
                    site_id = item.get('site_id')
                    if not order_id or site_id is None:
                        logger.error(f"Skipping item: Missing order_id or site_id - {item}")
                        continue
                    site_order_key = f"{site_id}-{order_id}"
                    if site_order_key in processed_site_ids:
                        logger.info(f"Skipping duplicate: {site_order_key}")
                        continue
                    if site_id_queue.qsize() >= MAX_QUEUE_SIZE:
                        logger.warning("Queue full; skipping enqueue")
                        break
                    items_to_process.append((site_id, order_id))
                    site_id_queue.put((site_id, order_id))
                    logger.info(f"Queueing site ID {site_id} with order ID {order_id}")
            
            if not site_id_queue.empty():
                site_ids = []
                order_ids = []
                with QUEUE_LOCK:
                    while not site_id_queue.empty() and len(site_ids) < MAX_QUEUE_SIZE:
                        site_id, order_id = site_id_queue.get()
                        site_ids.append(site_id)
                        order_ids.append(order_id)
                logger.info(f"Processing {len(site_ids)} site IDs from queue: {site_ids}")
                
                if not tab_handles:
                    logger.error("No tabs available")
                    continue
                
                num_tabs = len(tab_handles)
                batch_size = (len(site_ids) + num_tabs - 1) // num_tabs  # Divide evenly
                with ThreadPoolExecutor(max_workers=num_tabs) as executor:
                    futures = []
                    for i, handle in enumerate(tab_handles):
                        start = i * batch_size
                        end = min(start + batch_size, len(site_ids))
                        if start >= end:
                            break
                        futures.append(executor.submit(
                            capture_topology,
                            driver,
                            wait,
                            site_ids[start:end],
                            order_ids[start:end],
                            handle
                        ))
                    
                    for future in as_completed(futures):
                        capture_results = future.result()
                        save_results(capture_results)
                
                clean_output_folder()
            else:
                logger.info("No valid site IDs in queue, waiting for next cycle...")
        
        except WebDriverException as e:
            logger.error(f"WebDriver crashed: {str(e)}, stack trace: {traceback.format_exc()}")
            error_screenshot = save_screenshot(driver, prefix="webdriver_crash", as_base64=True)
            if error_screenshot:
                logger.error(f"Base64 error screenshot for WebDriver crash: {error_screenshot[:100]}... (truncated)")
            else:
                logger.error("Failed to capture base64 error screenshot for WebDriver crash")
            cleanup_driver()
            try:
                initialize_driver_and_login()
                logger.info("Driver reinitialized successfully")
            except Exception as init_e:
                logger.error(f"Failed to reinitialize driver: {str(init_e)}")
                time.sleep(60)
                continue
        except Exception as e:
            logger.error(f"Error in queue processing: {str(e)}, stack trace: {traceback.format_exc()}")
            error_screenshot = save_screenshot(driver, prefix="queue_error", as_base64=True)
            if error_screenshot:
                logger.error(f"Base64 error screenshot for queue processing: {error_screenshot[:100]}... (truncated)")
            else:
                logger.error("Failed to capture base64 error screenshot for queue processing")
        finally:
            elapsed = time.time() - start_time
            sleep_time = max(0, 60 - elapsed)
            logger.info(f"Queue iteration took {elapsed:.2f}s, sleeping for {sleep_time:.2f}s")
            time.sleep(sleep_time)

def initialize_driver_and_login():
    """Initialize WebDriver, log in, navigate to topology page, and open tabs based on site count."""
    global driver, wait, long_wait, tab_handles
    for attempt in range(MAX_RETRIES):
        try:
            driver = setup_driver()
            wait = WebDriverWait(driver, 30)
            long_wait = WebDriverWait(driver, 60)
            if not login(driver, wait):
                raise Exception("Initial login failed")
            if not navigate_to_topology(driver, long_wait):
                raise Exception("Initial topology navigation failed")
            
            # Fetch initial sites to determine tab count
            items = fetch_site_ids_from_api()
            num_tabs = 3 if len(items) > 10 else 1  # 3 tabs if >10 sites, else 1 tab
            logger.info(f"Initial site count: {len(items)}, opening {num_tabs} tab(s)")
            
            tab_handles.append(driver.current_window_handle)  # Main tab
            for i in range(num_tabs - 1):  # Open additional tabs if needed
                driver.execute_script("window.open('');")
                new_handle = driver.window_handles[-1]
                driver.switch_to.window(new_handle)
                if not navigate_to_topology(driver, long_wait):
                    raise Exception(f"Topology navigation failed for tab {i+2}")
                tab_handles.append(new_handle)
                logger.info(f"Opened and navigated tab {i+2}")
            
            driver.switch_to.window(tab_handles[0])
            logger.info(f"Initialized {len(tab_handles)} tab(s), ready for processing")
            return
        except Exception as e:
            logger.error(f"Initialization attempt {attempt + 1} failed: {str(e)}, stack trace: {traceback.format_exc()}")
            if driver:
                error_screenshot = save_screenshot(driver, site_id="init_error", as_base64=True)
                if error_screenshot:
                    logger.error(f"Base64 error screenshot for initialization failure: {error_screenshot[:100]}... (truncated)")
                else:
                    logger.error("Failed to capture base64 error screenshot for initialization")
                cleanup_driver()
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY)
                continue
            raise
    logger.error(f"Failed to initialize driver after {MAX_RETRIES} attempts")
    raise Exception("Driver initialization failed")

def cleanup_driver():
    """Clean up WebDriver and close all tabs on server shutdown."""
    global driver, tab_handles
    if driver:
        try:
            for handle in tab_handles:
                try:
                    driver.switch_to.window(handle)
                    driver.close()
                    logger.info(f"Closed tab {handle}")
                except Exception as e:
                    logger.error(f"Error closing tab {handle}: {str(e)}")
            driver.quit()
            logger.info("WebDriver closed during cleanup")
        except Exception as e:
            logger.error(f"Error closing WebDriver during cleanup: {str(e)}")
        finally:
            driver = None
            tab_handles = []

# Register cleanup function
atexit.register(cleanup_driver)

# Start queue processing threads
queue_thread = threading.Thread(target=process_queue, daemon=True)
queue_thread.start()
post_thread = threading.Thread(target=process_post_queue, daemon=True)
post_thread.start()

@app.route('/status', methods=['GET'])
def status_endpoint():
    """Return the status of the server."""
    return jsonify({
        "status": "ready",
        "message": f"Server is running in {env} environment with {len(tab_handles)} tab(s), fetching site IDs from OWS API",
        "site_queue_size": site_id_queue.qsize(),
        "post_queue_size": post_queue.qsize(),
        "processed_site_count": len(processed_site_ids),
        "avg_time_per_site": "TODO: Implement metric"
    }), 200

if __name__ == "__main__":
    try:
        initialize_driver_and_login()
        app.run(debug=False, host='0.0.0.0', port=5000)
    except Exception as e:
        logger.error(f"Server startup failed: {str(e)}, stack trace: {traceback.format_exc()}")
        cleanup_driver()
        sys.exit(1)