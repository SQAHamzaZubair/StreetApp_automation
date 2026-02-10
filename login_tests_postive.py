from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

def test_login():
    """Test valid login with correct credentials"""
    
    # Credentials
    email = "hamza.zubair@techling.tech"
    password = "123456"
    
    # Start app
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.automation_name = "UiAutomator2"
    options.app = r"C:\Users\CW\Desktop\apk\streetapp.apk"
    options.auto_grant_permissions = True
    options.no_reset = True
    
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    time.sleep(5)
    
    # 1. Click guest mode (question mark)
    images = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
    if images:
        images[0].click()
    time.sleep(3)
    
    # 2. Click Login in modal
    login_elements = driver.find_elements(AppiumBy.XPATH, 
        "//*[contains(@text, 'Login') or contains(@content-desc, 'Login')]")
    if login_elements:
        login_elements[0].click()
    time.sleep(3)
    
    # 3. Enter email
    email_fields = driver.find_elements(AppiumBy.XPATH, 
        "//android.widget.EditText[@hint='Email Address']")
    if email_fields:
        email_field = email_fields[0]
        email_field.click()
        time.sleep(1)
        email_field.clear()
        time.sleep(1)
        email_field.send_keys(email)
    time.sleep(1)
    
    # 4. Enter password
    password_fields = driver.find_elements(AppiumBy.XPATH, 
        "//android.widget.EditText[@hint='Password']")
    if password_fields:
        password_field = password_fields[0]
        password_field.click()
        time.sleep(1)
        password_field.send_keys(password)
    time.sleep(1)
    
    # 5. Click Login button
    login_buttons = driver.find_elements(AppiumBy.XPATH,
        "//android.widget.Button[@content-desc='Login']")
    if login_buttons:
        login_buttons[0].click()
    
    # 6. Wait for response
    time.sleep(10)
    
    # 7. Check result
    page_source = driver.page_source
    
    # If email is still visible, we're still on login page (FAIL)
    if "hamza.zubair@techling.tech" in page_source:
        result = "FAIL - Still on login page"
    else:
        result = "PASS - Successfully logged in"
    
    driver.quit()
    return result

# Run the test
print("Starting login test...")
result = test_login()
print(f"Result: {result}")