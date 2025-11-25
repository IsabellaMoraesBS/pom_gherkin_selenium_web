from behave import given, when, then
from pages.home_page import HomePage
from pages.news_page import NewsPage

@given("que estou na página inicial da BBC")
def step_impl(context):
    context.home = HomePage(context.driver)
    context.home.open_home()

@when('eu clico no menu "News"')
def step_impl(context):
    context.home.click_news()

@then("a página de notícias deve ser exibida")
def step_impl(context):
    news = NewsPage(context.driver)
    assert news.is_news_page()
