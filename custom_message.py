from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

# ========== SETTINGS ==========
phone_number = "923267672608"  # without +
start_minutes = 30
# ==============================

# Open Chrome
driver = webdriver.Chrome(ChromeDriverManager().install())
driver.get("https://web.whatsapp.com")

print("Scan QR Code if not logged in...")
time.sleep(20)   # time to scan QR first time

# Open chat directly using WhatsApp URL
chat_url = f"https://web.whatsapp.com/send?phone={phone_number}&text&app_absent=0"
driver.get(chat_url)

time.sleep(10)

# Find message box
msg_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')

# Send first message
msg_box.send_keys(f"{start_minutes} mins left 🎉")
msg_box.send_keys(Keys.ENTER)

# Countdown loop
for mins in range(start_minutes - 1, 0, -1):
    time.sleep(60)   # wait 1 minute
    
    msg_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
    msg_box.send_keys(f"{mins} mins left 🎉")
    msg_box.send_keys(Keys.ENTER)
    
    print(f"Sent: {mins} mins left")

# Final message
msg_box.send_keys("🎂 Happy Birthday!!! 🎉")
msg_box.send_keys(Keys.ENTER)

print("Countdown completed.")
