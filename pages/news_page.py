from pages.base_page import BasePage

class NewsPage(BasePage):

    def is_news_page(self):
        return "bbc.com/news" in self.driver.current_url
