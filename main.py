import time
from plyer import notification
while True:
    print("please sip some water")
    notification.notify(
        title = "Please sip some water",
        message = "It's time to drink some water!"
    )
    time.sleep(3600) 