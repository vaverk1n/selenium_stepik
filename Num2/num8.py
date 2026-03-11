from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
import time
import math

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/explicit_wait2.html")
    
    # Говорим Selenium проверять в течение 12 секунд, пока цена не станет $100
    price = WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )
    
    # Как только цена стала $100, нажимаем кнопку Book
    book_button = browser.find_element(By.ID, "book")
    book_button.click()
    
    # Далее решаем математическую задачу (как в предыдущих заданиях)
    # Находим значение x
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    
    # Вычисляем результат
    y = calc(x)
    
    # Вводим ответ
    input_answer = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_answer.send_keys(y)
    
    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "#solve")
    submit_button.click()
    
finally:
    # Успеваем скопировать код за 30 секунд
    time.sleep(30)
    browser.quit()