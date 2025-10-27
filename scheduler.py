from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from messages import MESSAGES

scheduler = BackgroundScheduler()
latest_message = {"title": None, "body": None, "timestamp": None}


def trigger_message(title, body):
    latest_message["title"] = title
    latest_message["body"] = body
    latest_message["timestamp"] = datetime.now().isoformat()
    print(f"[{latest_message['timestamp']}] Sent: {title}")


def start_scheduler():
    for msg in MESSAGES:
        scheduler.add_job(
            trigger_message,
            "cron",
            hour=msg["time"].hour,
            minute=msg["time"].minute,
            args=[msg["title"], msg["body"]],
        )
    scheduler.start()
