from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/alert_accept.html")
    
    # Нажимаем на кнопку для вызова confirm
    journey_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    journey_button.click()
    
    # Переключаемся на всплывающее окно confirm и принимаем его
    confirm = browser.switch_to.alert
    confirm.accept()
    
    # После принятия confirm попадаем на новую страницу с капчей
    # Находим значение x
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    
    # Вычисляем результат
    y = calc(x)
    
    # Вводим ответ
    input_answer = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_answer.send_keys(y)
    
    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()
    
finally:
    # Успеваем скопировать код за 30 секунд
    time.sleep(30)
    browser.quit()