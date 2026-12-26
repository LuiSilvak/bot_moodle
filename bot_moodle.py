from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import urljoin
import time

def configurar_driver():
    # A partir da versão 4.6, o Selenium baixa sozinho o ChromeDriver compatível
    return webdriver.Chrome()

def login_moodle(driver, url, usuario, senha):
    driver.get(url)
    time.sleep(5)

    # Localiza os campos de login
    campo_usuario = driver.find_element(By.ID, "username")
    campo_senha = driver.find_element(By.ID, "password")

    # Preenche os campos de login
    campo_usuario.send_keys(usuario)
    campo_senha.send_keys(senha)

    # Clica no botão de login
    botao_login = driver.find_element(By.ID, "loginbtn")
    botao_login.click()

    time.sleep(5)

def acessar_curso(driver, url, nome_curso):
    # Abre a lista de cursos (após o login, o Moodle mostra o painel do usuário)
    driver.get(urljoin(url, "../course/index.php"))
    time.sleep(5)

    # Procura o curso pelo nome e abre o endereço do link
    links = driver.find_elements(By.CSS_SELECTOR, ".coursebox .coursename a")
    for link in links:
        if nome_curso.lower() in link.text.lower():
            driver.get(link.get_attribute("href"))
            time.sleep(5)
            return True
    return False

def listar_secoes(driver):
    # Lista as seções dentro do curso
    secoes = driver.find_elements(By.CLASS_NAME, "sectionname")
    print("Seções disponíveis no curso:")
    for secao in secoes:
        if secao.text.strip():
            print("-", secao.text.strip())

def main():
    # Configuração do driver
    driver = configurar_driver()

    try:
        # Dados de login e URL
        url_moodle = "https://sandbox.moodledemo.net/login/index.php"
        usuario = "student"
        senha = "sandbox24"

        # Acessa o Moodle e faz login
        login_moodle(driver, url_moodle, usuario, senha)

        # Acessa um curso específico
        nome_curso = "My first course"
        if acessar_curso(driver, url_moodle, nome_curso):
            listar_secoes(driver)
        else:
            print("Curso não encontrado.")
    finally:
        # Fecha o navegador
        driver.quit()

if __name__ == "__main__":
    main() 
