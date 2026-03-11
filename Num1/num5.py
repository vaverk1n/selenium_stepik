from selenium import webdriver
from selenium.webdriver.common.by import By
import time

link = "http://suninjuly.github.io/find_xpath_form"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # Заполняем поля формы (как и раньше)
    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.NAME, "last_name")
    input2.send_keys("Petrov")
    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")
    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")

    # Ищем кнопку по тексту с помощью XPath
    # Вариант 1: По точному тексту кнопки
    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    
    # Вариант 2: По тексту с игнорированием регистра (если нужно)
    # button = browser.find_element(By.XPATH, "//button[contains(text(), 'Submit')]")
    
    # Вариант 3: По атрибуту type="submit" (но на странице их может быть много)
    # button = browser.find_element(By.XPATH, "//button[@type='submit']")
    
    button.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    browser.quit()