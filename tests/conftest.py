import pytest
from pathlib import Path
import json
from utils.helper import read_json_data,read_excel_data
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

#import sys
#import os
#sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.loginpage import LoginPage
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
# ---------------------- WebDriver Fixture ----------------------
@pytest.fixture
def driver():
    # 2) build options
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless")  # optional

    # 3) prepare service via webdriver-manager
    driver_path = ChromeDriverManager().install()
    service = Service(driver_path)

    # 4) start browser
    driver = webdriver.Chrome(service=service, options=options)

    # Hand over to the test
    yield driver

    # teardown - always quit the browser
    driver.quit()
# ---------------------- Page Fixture ----------------------
@pytest.fixture
def login_page(driver):
    """Fixture to return LoginPage object"""
    return LoginPage(driver)

# ----------------------Json Test Data Fixture ----------------------

@pytest.fixture(scope="session")
def json_data(request):
    """Loads JSON test data once per session"""
    root = Path(request.config.rootpath)
    file_path = root / "test_data" / "login_data.json"
    return read_json_data(file_path)

@pytest.fixture(scope="session")
def excel_data(request):
    root=Path(request.config.rootpath)
    file=root/"test_data"/"login_data.xlsx"
    return read_excel_data(file)
