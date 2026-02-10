from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

def test_google_login():
    """Test Google login functionality"""
    
    print("🚀 Testing Google Login")
    print("="*50)
    
    # Setup app
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.automation_name = "UiAutomator2"
    options.app = r"C:\Users\CW\Desktop\apk\streetapp.apk"
    options.auto_grant_permissions = True
    options.no_reset = True
    
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    time.sleep(8)
    
    try:
        # 1. Click guest mode
        print("🎯 Clicking guest mode...")
        images = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
        if images:
            images[0].click()
            print("✅ Guest mode clicked")
        time.sleep(3)
        
        # 2. Click Login in modal
        print("📋 Clicking login in modal...")
        login_elements = driver.find_elements(AppiumBy.XPATH, 
            "//*[contains(@text, 'Login') or contains(@content-desc, 'Login')]")
        if login_elements:
            login_elements[0].click()
            print("✅ Login clicked")
        time.sleep(3)
        
        # 3. Click "Connect with Google" button
        print("🔵 Clicking 'Connect with Google'...")
        
        # Method 1: Accessibility ID (Recommended)
        try:
            google_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Connect with Google")
            google_button.click()
            print("✅ Clicked using Accessibility ID")
        except:
            # Method 2: XPath
            try:
                google_button = driver.find_element(AppiumBy.XPATH, 
                    '//android.widget.ImageView[@content-desc="Connect with Google"]')
                google_button.click()
                print("✅ Clicked using XPath")
            except:
                # Method 3: UiSelector
                try:
                    google_button = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                        'new UiSelector().description("Connect with Google")')
                    google_button.click()
                    print("✅ Clicked using UiSelector")
                except:
                    # Method 4: Alternative XPath
                    try:
                        google_button = driver.find_element(AppiumBy.XPATH,
                            '//*[@content-desc="Connect with Google"]')
                        google_button.click()
                        print("✅ Clicked using alternative XPath")
                    except Exception as e:
                        print(f"❌ Could not find Google button: {e}")
                        return "FAIL"
        
        time.sleep(5)  # Wait for Google login dialog
        
        # 4. Select email from Google dialog
        print("📧 Selecting Google account...")
        
        # Google dialog might show multiple accounts
        # Look for email: sqahamzazubair@gmail.com
        try:
            # Method 1: Look for email in list
            email_elements = driver.find_elements(AppiumBy.XPATH,
                "//*[contains(@text, 'sqahamzazubair@gmail.com') or contains(@text, 'hamza zubair')]")
            
            if email_elements:
                email_elements[0].click()
                print("✅ Selected Google account: sqahamzazubair@gmail.com")
            else:
                # Method 2: Look for any email element
                emails = driver.find_elements(AppiumBy.XPATH,
                    "//android.widget.TextView[contains(@text, '@gmail.com')]")
                if emails:
                    emails[0].click()
                    print(f"✅ Selected Google account: {emails[0].text}")
                else:
                    # Method 3: Look for account list items
                    accounts = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.LinearLayout")
                    for account in accounts:
                        try:
                            text = account.text or ""
                            if "hamza" in text.lower() or "sqahamzazubair" in text.lower():
                                account.click()
                                print("✅ Selected Google account")
                                break
                        except:
                            continue
        
        except Exception as e:
            print(f"⚠️ Could not select account: {e}")
        
        time.sleep(8)  # Wait for Google authentication
        
        # 5. Check if redirected to dashboard
        print("🔍 Checking if redirected to dashboard...")
        time.sleep(5)
        
        page_source = driver.page_source
        
        # Check for dashboard indicators
        dashboard_indicators = ["Home", "Dashboard", "Welcome", "Profile", "Logout"]
        is_on_dashboard = any(indicator in page_source for indicator in dashboard_indicators)
        
        # Check if still on login page
        login_indicators = ["Email Address", "Password", "Connect with Google"]
        is_on_login = any(indicator in page_source for indicator in login_indicators)
        
        if is_on_dashboard and not is_on_login:
            print("✅ SUCCESS: Redirected to dashboard after Google login")
            result = "PASS"
        else:
            print("❌ FAIL: Not redirected to dashboard")
            print(f"   Dashboard indicators found: {is_on_dashboard}")
            print(f"   Login indicators found: {is_on_login}")
            
            # Take screenshot for debugging
            driver.save_screenshot("google_login_failed.png")
            print("📸 Screenshot saved: google_login_failed.png")
            result = "FAIL"
        
        driver.quit()
        return result
        
    except Exception as e:
        print(f"🔥 ERROR: {str(e)}")
        try:
            driver.save_screenshot("google_login_error.png")
            print("📸 Screenshot saved: google_login_error.png")
            driver.quit()
        except:
            pass
        return "ERROR"

# Run the test
print("\n" + "="*50)
result = test_google_login()
print("="*50)
print(f"\n🎯 Result: {result}")