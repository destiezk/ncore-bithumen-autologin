import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def login(url, user_id_field, pass_id_field, u_name, u_pass):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    driver = None
    for i in range(10):
        try:
            driver = webdriver.Remote(
                command_executor='http://selenium:4444/wd/hub',
                options=options
            )
            break
        except Exception:
            print(f"[{url}] waiting for selenium... ({i+1}/10)...")
            time.sleep(3)

    if not driver:
        print(f"can't connect to selenium ({url})")
        return

    try:
        print(f"opening: {url}")
        driver.get(url)
        time.sleep(5)
        
        driver.find_element(By.NAME, user_id_field).send_keys(u_name)
        driver.find_element(By.NAME, pass_id_field).send_keys(u_pass)
        
        driver.find_element(By.NAME, user_id_field).submit()
        
        time.sleep(10)

        page_content = driver.page_source.lower()
        success_keywords = ["Kilépés", "kilépés", "logout", "kijelentkezés", "kijelentkezes", "exit", "búcsú"]
        
        is_logged_in = any(word in page_content for word in success_keywords)

        if is_logged_in:
            print(f"login successful: {url} - (date: {time.ctime()})")
        else:
            print(f"login failed: {url} - logout button not found, is the login correct?")
            
    except Exception as e:
        print(f"login failed, error: ({url}): {e}")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    print("launching autologin...")
    
    login("https://ncore.pro/login.php", "nev", "pass", "username_here", "password_here")
    
    login("https://bithumen.be/login.php", "username", "password", "username_here", "password_here")
    
    print("quitting autologin...")
