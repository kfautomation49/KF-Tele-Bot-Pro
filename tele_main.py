import threading
from tele_dashboard import run_dashboard
from tele_telegram import run_telegram
from tele_database import create_db

if __name__ == "__main__":

    create_db()

    # TELEGRAM BOT THREAD
    threading.Thread(target=run_telegram, daemon=True).start()

    # TKINTER UI (MAIN THREAD)
    run_dashboard()
