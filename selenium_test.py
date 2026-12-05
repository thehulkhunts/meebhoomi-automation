from selenium import webdriver

# intialize the Chrome driver
driver = webdriver.Chrome()

#open google.com
driver.get("https://www.google.com")

#print the title of the page
print("Title of the page:", driver.title)

# print current url of the page
print("Current URL of the page:", driver.current_url)

# close the browser
driver.quit()
