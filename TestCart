from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

# fill the username and password to login and press automatically on button called login for inside of page
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# verify the cart doesn't have any product
cart = driver.find_element(By.CLASS_NAME, "shopping_cart_container").text
assert cart == "", "There are items in the shopping cart"
print("There aren't any product on the cart")

#click on cart button
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
driver.find_element(By.ID, "checkout").click()

# make the selenium fill the fields for complete the checkout
driver.find_element(By.ID, "first-name").send_keys("Jose")
driver.find_element(By.ID, "last-name").send_keys("Polo")
driver.find_element(By.ID, "postal-code").send_keys("11024")

driver.find_element(By.ID, "continue").click()

assert "checkout-step-two" in driver.current_url, "The system didn't allow complete the checkout"
print("The system allowed complete the checkout without any product")

driver.find_element(By.ID, "finish").click()

time.sleep(20)
