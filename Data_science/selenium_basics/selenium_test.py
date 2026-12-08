from selenium import webdriver


driver = webdriver.Chrome();


driver.get("http://selenium.dev");


input(" A wait enter from user! ")

driver.quit()