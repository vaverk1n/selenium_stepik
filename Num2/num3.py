from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

try:
    # Открываем страницу (можно подставить любую из двух: selects1.html или selects2.html)
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/selects1.html")  # или selects2.html
    
    # Находим элементы с числами
    num1_element = browser.find_element(By.CSS_SELECTOR, "#num1")
    num2_element = browser.find_element(By.CSS_SELECTOR, "#num2")
    
    # Получаем текст чисел и преобразуем в целые числа
    num1 = int(num1_element.text)
    num2 = int(num2_element.text)
    
    # Вычисляем сумму
    sum_result = num1 + num2
    print(f"Найдены числа: {num1} и {num2}, сумма = {sum_result}")
    
    # Находим выпадающий список и выбираем нужное значение
    select = Select(browser.find_element(By.CSS_SELECTOR, "#dropdown"))
    select.select_by_value(str(sum_result))  # Важно! Передаём строку, а не число
    
    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()
    
finally:
    # Успеваем скопировать код за 30 секунд
    time.sleep(30)
    browser.quit()