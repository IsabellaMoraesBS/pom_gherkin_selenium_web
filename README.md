# Projeto de Automação de Testes Web

Automação utilizando **Python**, **Selenium WebDriver**, **Behave
(BDD)** e arquitetura **Page Object Model (POM)**.

## 📂 Estrutura do Projeto

    pages/
      base_page.py
      home_page.py
      news_page.py

    tests/features/
      bbc.feature
      environment.py
      steps/
        bbc_steps.py

    requirements.txt
    README.md

## 🧱 Arquitetura

-   **POM** para organizar páginas e ações
-   **Gherkin** para cenários BDD
-   **Behave** para execução dos passos
-   **Selenium** para automação do navegador

## ▶️ Como Executar

### 1. Criar ambiente virtual

    python -m venv venv

### 2. Ativar ambiente

Windows:

    venv\Scripts\activate

### 3. Instalar dependências

    pip install -r requirements.txt

### 4. Executar os testes

    behave tests/features

## 🧪 Objetivo

Demonstrar uma automação simples utilizando boas práticas de POM e BDD
com Selenium e Behave.
