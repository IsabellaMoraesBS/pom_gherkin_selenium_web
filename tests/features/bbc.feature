Feature: Navegação no menu da BBC
  Scenario: Usuário acessa a página de notícias
    Given que estou na página inicial da BBC
    When eu clico no menu "News"
    Then a página de notícias deve ser exibida
