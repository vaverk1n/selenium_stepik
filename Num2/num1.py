from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

# Функция для вычисления значения по формуле
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/math.html")
    
    # Находим элемент со значением x
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")  # ID элемента, содержащего x
    x = x_element.text  # Получаем текст (значение x)
    print(f"Найдено значение x: {x}")
    
    # Вычисляем результат функции
    y = calc(x)
    print(f"Вычисленный результат y: {y}")
    
    # Вводим ответ в текстовое поле
    input_answer = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_answer.send_keys(y)
    
    # Отмечаем checkbox "I'm the robot"
    robot_checkbox = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    robot_checkbox.click()
    
    # Выбираем radiobutton "Robots rule!"
    robots_radio = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    robots_radio.click()
    
    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()
    
finally:
    # Успеваем скопировать код за 30 секунд
    time.sleep(30)
    browser.quit()