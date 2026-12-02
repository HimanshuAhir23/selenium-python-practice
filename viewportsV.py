import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Edge()
viewports=[(375,667),(440,946),(1032,1376),(960,1440),(1280,800)]

try:
    for width,height in viewports:
        driver.get("https://www.instagram.com/?hl=en")
        driver.set_window_size(width,height)
        print(f"Testing viewport: {width} x {height}")
        time.sleep(4)
        driver.find_element(By.CSS_SELECTOR,"div[class='x1ja2u2z x78zum5 x2lah0s x1n2onr6 xl56j7k x6s0dn4 xozqiw3 x1q0g3np x972fbf x10w94by x1qhh985 x14e42zd x9f619 xjbqb8w xqbgfmv xbe3n85 x7a1id4 x1d9i5bo x1xila8y x1bumbmr xc8cyl1']").click()
        driver.back()
        time.sleep(2)
        

finally:
    input("eneter a key to close")
    driver.quit()
    
        
