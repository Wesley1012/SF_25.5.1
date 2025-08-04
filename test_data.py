from selenium.webdriver.common.by import By


elements = (
    ("pf_header_xpath", By.XPATH, '//nav[@class="navbar navbar-expand-lg navbar-light bg-light"]'),
    ("pf_header_css", By.CSS_SELECTOR, '.navbar.navbar-expand-lg.navbar-light.bg-light'),
    ("pf_logo_xpath", By.XPATH, '//a[@class="navbar-brand header2"]'),
    ("pf_logo_css", By.CSS_SELECTOR, '.navbar-brand.header2'),
    ("my_pets_xpath", By.XPATH, '//ul[@class="navbar-nav"]//a[@href="/my_pets"]'),
    ("my_pets_css", By.CSS_SELECTOR, 'ul.navbar-nav a[href="/my_pets"]'),
    ("all_pets_xpath", By.XPATH, '//ul[@class="navbar-nav"]//a[@href="/all_pets"]'),
    ("all_pets_css", By.CSS_SELECTOR, 'ul.navbar-nav a[href="/all_pets"]'),
    ("button_exit_xpath", By.XPATH, '//button[@class="btn btn-outline-secondary"]'),
    ("button_exit_css", By.CSS_SELECTOR, 'button.btn.btn-outline-secondary'),
    ("title_xpath", By.XPATH, '//h1[@class="text-center"]'),
    ("title_css", By.CSS_SELECTOR, 'h1.text-center'),
    ("card_pet_xpath", By.XPATH, '//div[@class="card"]'),
    ("card_pet_css", By.CSS_SELECTOR, 'div.card'),
    ("img_card_xpath", By.XPATH, '//img[@class="card-img-top"]'),
    ("img_card_css", By.CSS_SELECTOR, 'img.card-img-top'),
    ("name_pet_xpath", By.XPATH, '//h5[@class="card-title"]'),
    ("name_pet_css", By.CSS_SELECTOR, 'h5.card-title'),
    ("age_pet_xpath", By.XPATH, '//p[@class="card-text"]'),
    ("age_pet_css", By.CSS_SELECTOR, 'p.card-text'))

