import pywhatkit as kit
import pyautogui
import time

phone_number = "+923267672608"
message = "Hello, this is an automated message."
count = 5   # number of times to send

print("Opening WhatsApp...")

# Open chat and send first message
kit.sendwhatmsg_instantly(phone_number, message, wait_time=10, tab_close=False)

time.sleep(5)

for i in range(count - 1):   # first message already sent
    pyautogui.typewrite(message)
    time.sleep(0.5)
    pyautogui.press("enter")
    print(f"Sent {i+2}")
    time.sleep(2)   # delay between messages

print("Finished.")
