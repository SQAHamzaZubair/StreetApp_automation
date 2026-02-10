from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "emulator-5554"
options.automation_name = "UiAutomator2"
options.app = r"C:\Users\CW\Desktop\apk\streetapp.apk"

# ✅ Automatically grant all permissions
options.auto_grant_permissions = True

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

print("✅ App automatically opened in emulator with permissions granted")
time.sleep(900)  # Keep app open for 15 mins
