import time
from plyer import notification

def send_notification():
    # while True:
    notification.notify(
        title="Take a Break!",
        message="It's time to take a short break and drink water..!!!",
        timeout=10
    )

send_notification()