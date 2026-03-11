# test_selenium.py
try:
    import selenium
    print(" Selenium найден!")
    print(f"   Версия: {selenium.__version__}")
except ImportError:
    print("Selenium не найден. Проверь установку.")