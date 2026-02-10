from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

def run_test(test_name, email, password, should_succeed):
    """Run a single login test"""
    print(f"\n🔵 Running Test: {test_name}")
    print(f"   📧 Email: {email if email else '[EMPTY]'}")
    print(f"   🔑 Password: {'*' * len(password) if password else '[EMPTY]'}")
    
    # Start app
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.automation_name = "UiAutomator2"
    options.app = r"C:\Users\CW\Desktop\apk\streetapp.apk"
    options.auto_grant_permissions = True
    options.no_reset = False  # Reset app state
    
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    time.sleep(8)  # Wait for app to load
    
    try:
        # 1. Click guest mode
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
            
            if email:  # Only enter if email is not empty
                email_field.send_keys(email)
        time.sleep(1)
        
        # 4. Enter password
        password_fields = driver.find_elements(AppiumBy.XPATH, 
            "//android.widget.EditText[@hint='Password']")
        if password_fields:
            password_field = password_fields[0]
            password_field.click()
            time.sleep(1)
            
            if password:  # Only enter if password is not empty
                password_field.send_keys(password)
        time.sleep(1)
        
        # Hide keyboard if visible
        try:
            driver.hide_keyboard()
        except:
            pass
        
        # 5. Click Login button
        login_buttons = driver.find_elements(AppiumBy.XPATH,
            "//android.widget.Button[@content-desc='Login']")
        if login_buttons:
            login_buttons[0].click()
        
        # 6. Wait for response
        time.sleep(8)
        
        # 7. Check result
        page_source = driver.page_source
        
        # Check if still on login page
        is_login_page = ("Email Address" in page_source or "Password" in page_source)
        
        # Determine result
        if should_succeed:
            # Should NOT be on login page
            if not is_login_page:
                print("   ✅ PASS - Login Successful")
                result = "PASS"
            else:
                print("   ❌ FAIL - Login Failed (but should succeed)")
                result = "FAIL"
        else:
            # Should STAY on login page
            if is_login_page:
                print("   ✅ PASS - Login Failed as Expected")
                result = "PASS"
            else:
                print("   ❌ FAIL - Login Succeeded (but should fail)")
                result = "FAIL"
        
        driver.quit()
        time.sleep(2)  # Wait between tests
        return result
        
    except Exception as e:
        print(f"   🔥 ERROR: {str(e)}")
        try:
            driver.quit()
        except:
            pass
        time.sleep(2)
        return "ERROR"

# ================= TEST CASES =================

print("="*60)
print("🚀 COMPLETE LOGIN TEST SUITE")
print("="*60)

# Store results
results = []

print("\n🔴 NEGATIVE TEST CASES (Should FAIL):")
print("-" * 40)

# Test 1: Wrong email, correct password
results.append(("1. Wrong Email", 
               run_test("Wrong Email", "wrong@email.com", "123456", False)))

# Test 2: Correct email, wrong password
results.append(("2. Wrong Password", 
               run_test("Wrong Password", "hamza.zubair@techling.tech", "wrongpass", False)))

# Test 3: Empty email, correct password
results.append(("3. Empty Email", 
               run_test("Empty Email", "", "123456", False)))

# Test 4: Correct email, empty password
results.append(("4. Empty Password", 
               run_test("Empty Password", "hamza.zubair@techling.tech", "", False)))

# Test 5: Both fields empty
results.append(("5. Both Empty", 
               run_test("Both Empty", "", "", False)))

# Test 6: Invalid email format
results.append(("6. Invalid Email Format", 
               run_test("Invalid Email Format", "notanemail", "123456", False)))

print("\n🟢 POSITIVE TEST CASE (Should SUCCEED):")
print("-" * 40)

# Test 7: Both correct (positive test)
results.append(("7. Valid Login", 
               run_test("Valid Login", "hamza.zubair@techling.tech", "123456", True)))

# ================= RESULTS SUMMARY =================

print("\n" + "="*60)
print("📊 TEST RESULTS SUMMARY")
print("="*60)

passed = 0
total = len(results)

for test_name, result in results:
    if result == "PASS":
        print(f"✅ {test_name}: PASS")
        passed += 1
    elif result == "FAIL":
        print(f"❌ {test_name}: FAIL")
    else:
        print(f"🔥 {test_name}: ERROR")

print("="*60)
print(f"📈 PASSED: {passed}/{total}")
print(f"📉 FAILED: {total-passed}/{total}")
print("="*60)

if passed == total:
    print("\n🎉 ALL TESTS PASSED!")
elif passed >= total - 2:
    print(f"\n⚠️ {total-passed} test(s) failed")
else:
    print(f"\n❌ {total-passed} test(s) failed")