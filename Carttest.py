from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")

# find the usernames and passwords

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

#  choose the whatever items use the next line of code
driver.find_element(By.CSS_SELECTOR, ".btn_primary.btn_inventory").click()
# for verify the itmes is correctly put the next code
cart = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
assert cart == "1", "Items was not added to cart"
print("Item added to cart successfully")

driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
# verify we landed on the checkout page by checking URL
assert "cart" in driver.current_url, "Did not navigates to cart page"
print("Navigated to cart successfully")

driver.find_element(By.ID, "checkout").click()
assert "checkout" in driver.current_url, "Did not navigates to checkout page"
driver.find_element(By.ID, "first-name").send_keys("Jose")
driver.find_element(By.ID, "last-name").send_keys("Andres")
driver.find_element(By.ID, "postal-code").send_keys("12345")
driver.find_element(By.ID, "continue").click()
print(driver.current_url)
time.sleep(2)
driver.find_element(By.ID, "finish").click()

print(driver.current_url)

assert "checkout-complete" in driver.current_url, "Did not reach order summary"
print("The checkout completed")
time.sleep(59)
driver.quit()