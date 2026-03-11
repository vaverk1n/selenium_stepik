from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/huge_form.html")
    
    # Находим все элементы input на странице
    # Можно использовать любой из этих локаторов:
    # Вариант 1: По тегу input (найдет все поля ввода, включая скрытые)
    # elements = browser.find_elements(By.TAG_NAME, "input")
    
    # Вариант 2: По типу text (только текстовые поля) - наиболее точный
    elements = browser.find_elements(By.CSS_SELECTOR, "[type='text']")
    
    # Заполняем каждое поле произвольным текстом
    for element in elements:
        element.send_keys("Мой ответ")
    
    # Находим и нажимаем кнопку
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()