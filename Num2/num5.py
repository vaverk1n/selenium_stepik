from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/file_input.html")
    
    # Заполняем текстовые поля
    first_name = browser.find_element(By.CSS_SELECTOR, "[name='firstname']")
    first_name.send_keys("Ivan")
    
    last_name = browser.find_element(By.CSS_SELECTOR, "[name='lastname']")
    last_name.send_keys("Petrov")
    
    email = browser.find_element(By.CSS_SELECTOR, "[name='email']")
    email.send_keys("ivan.petrov@example.com")
    
    # Создаем временный текстовый файл
    # Получаем путь к текущей директории
    current_dir = os.path.abspath(os.path.dirname(__file__))
    # Создаем полный путь к файлу
    file_path = os.path.join(current_dir, "bio.txt")
    
    # Записываем в файл какой-то текст (можно пустой)
    with open(file_path, "w") as file:
        file.write("This is my bio for the test task.")
    
    # Находим элемент для загрузки файла
    file_input = browser.find_element(By.CSS_SELECTOR, "[type='file']")
    # Отправляем путь к файлу
    file_input.send_keys(file_path)
    
    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()
    
finally:
    # Успеваем скопировать код за 30 секунд
    time.sleep(30)
    browser.quit()
    # После завершения можно удалить созданный файл (опционально)
    # if os.path.exists(file_path):
    #     os.remove(file_path)