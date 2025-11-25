from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):
    URL = "https://www.bbc.com/"
    NEWS_LINK = (By.LINK_TEXT, "News")

    def open_home(self):
        self.driver.get(self.URL)

    def click_news(self):
        self.driver.find_element(*self.NEWS_LINK).click()
