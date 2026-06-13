import time
from tele_controller import controller


def bot_loop():
    while True:

        if not controller.is_running():
            time.sleep(0.5)
            continue

        print("BOT RUNNING...")
        time.sleep(1)
