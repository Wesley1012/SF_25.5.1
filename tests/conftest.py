from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
from selenium.webdriver.common.by import By
from test_data import elements
from time import sleep


def login():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get('https://petfriends.skillfactory.ru/login')

    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#email.form-control")))
    email_input.send_keys('testov@test.test')

    pass_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//*[@id='pass']")))
    pass_input.send_keys('kir101')

    button = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, '//button[@class="btn btn-success"]'))).click()
    return driver

@pytest.fixture()
def fixture_cards_tests():
    driver = login()
    driver.set_window_size(1400, 1000)
    driver.implicitly_wait(10)

    navbar_toggler = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, '//button[@class="navbar-toggler"]'))).click()
    sleep(2)
    yield driver, elements

    driver.quit()

@pytest.fixture()
def fixture_table_tests():
    driver = login()
    driver.set_window_size(1400, 1000)
    wait = WebDriverWait(driver, 10)

    navbar_toggler = wait.until(
        EC.presence_of_element_located((By.XPATH, '//button[@class="navbar-toggler"]')))
    navbar_toggler.click()

    my_pets_btn = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'ul.navbar-nav a[href="/my_pets"]')))
    my_pets_btn.click()

#Количество питомцев на таблице слева
    left_col_text = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, 'div[class=".col-sm-4 left"'))).text
    pets_count = int(left_col_text.split('\n')[1].split()[1])

# Строки с питомцами
    rows = wait.until(
        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, 'tbody tr')))

    names = []
    images = []
    pets_data = []
    unique_pets = set()

    for row in rows:
        cells = row.find_elements(By.TAG_NAME, 'td')
        name = cells[0].text
        age = cells[2].text

        names.append(name)
        if (img := row.find_element(By.TAG_NAME, 'img').get_attribute('src')) != "":
            images.append(img)
        pets_data.append([name, age])
        unique_pets.add((name, age))

    yield (driver, rows, names, images, pets_data, unique_pets, pets_count)

    driver.quit()