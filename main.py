from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from scheduler import start_scheduler, latest_message

app = FastAPI(title="Daily Notification Backend")

# Allow your mobile app to access it
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def start():
    start_scheduler()


@app.get("/latest-notification")
def get_latest_notification():
    return latest_message
