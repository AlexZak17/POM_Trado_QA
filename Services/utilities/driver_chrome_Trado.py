from time import sleep
import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait as WDW
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import pytest
import allure
import unittest
from dotenv import load_dotenv
import Services.pages.home_page as hp

load_dotenv()


class ChromeDriver(unittest.TestCase, hp.PopUpWindows):

    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.getenv("HEADLESS", "").lower() in {"1", "true", "yes"}:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")

        self.my_driver = webdriver.Chrome(options=options)
        self.my_driver.set_page_load_timeout(
            int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))
        )
        self.my_driver.get(os.getenv("TRADO_BASE_URL", "https://qa.trado.co.il/"))
        hp.PopUpWindows.choose_cocktail(self)

    def tearDown(self):
        sleep(1)
        self.my_driver.quit()







