from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get("https://SunInJuly.github.io/execute_script.html")
    
    # Находим элемент со значением x
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    print(f"Найдено значение x: {x}")
    
    # Вычисляем результат
    y = calc(x)
    print(f"Вычисленный результат y: {y}")
    
    # Находим поле для ввода ответа
    input_answer = browser.find_element(By.CSS_SELECTOR, "#answer")
    
    # Прокручиваем страницу так, чтобы поле стало видимым
    browser.execute_script("return arguments[0].scrollIntoView(true);", input_answer)
    
    # Вводим ответ
    input_answer.send_keys(y)
    
    # Находим и прокручиваем к checkbox
    robot_checkbox = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    browser.execute_script("return arguments[0].scrollIntoView(true);", robot_checkbox)
    robot_checkbox.click()
    
    # Находим и прокручиваем к radiobutton
    robots_radio = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    browser.execute_script("return arguments[0].scrollIntoView(true);", robots_radio)
    robots_radio.click()
    
    # Находим и прокручиваем к кнопке Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    browser.execute_script("return arguments[0].scrollIntoView(true);", submit_button)
    submit_button.click()
    
finally:
    time.sleep(30)
    browser.quit()