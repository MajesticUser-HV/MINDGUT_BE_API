# import os
# import uuid
# import datetime
# from google.oauth2.credentials import Credentials
# from google_auth_oauthlib.flow import Flow
# from googleapiclient.discovery import build

# SCOPES = ['https://www.googleapis.com/auth/calendar.events']
# CLIENT_SECRETS_FILE = "credentials.json"
# TOKEN_FILE = "token.json"

# def get_flow():
#     return Flow.from_client_secrets_file(
#         CLIENT_SECRETS_FILE,
#         scopes=SCOPES,
#         redirect_uri="https://api.mindgut.com/oauth2callback"
#     )

# def save_token(credentials):
#     with open(TOKEN_FILE, "w") as token:
#         token.write(credentials.to_json())

# def load_token():
#     if not os.path.exists(TOKEN_FILE):
#         return None
#     return Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

# def get_calendar_service():
#     creds = load_token()
#     if not creds:
#         raise Exception("Token not found. Authorize first.")
#     service = build("calendar", "v3", credentials=creds)
#     return service

# def create_meet_event(start_time: datetime.datetime, summary="Dietitian Appointment"):
#     service = get_calendar_service()
#     end_time = start_time + datetime.timedelta(hours=1)

#     event = {
#         "summary": summary,
#         "start": {"dateTime": start_time.isoformat(), "timeZone": "Asia/Kolkata"},
#         "end": {"dateTime": end_time.isoformat(), "timeZone": "Asia/Kolkata"},
#         "conferenceData": {
#             "createRequest": {"requestId": str(uuid.uuid4())}
#         }
#     }

#     event = service.events().insert(
#         calendarId="primary",
#         body=event,
#         conferenceDataVersion=1
#     ).execute()

#     return event.get("hangoutLink")
import os
import uuid
import datetime
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Path to your service account JSON
SERVICE_ACCOUNT_FILE = "/home/maanya_shekar08/mindgut-dd760-af9f68a966d7.json"

# Scopes required for Google Calendar
SCOPES = ["https://www.googleapis.com/auth/calendar"]

# ⚡ Use your real calendar ID (from Google Calendar settings)
CALENDAR_ID = "maanya.shekar08@gmail.com"

def get_calendar_service():
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )
    service = build("calendar", "v3", credentials=creds)
    return service

def create_meet_event(start_time: datetime.datetime, summary="Dietitian Appointment"):
    service = get_calendar_service()
    end_time = start_time + datetime.timedelta(hours=1)

    event = {
        "summary": summary,
        "start": {"dateTime": start_time.isoformat(), "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": end_time.isoformat(), "timeZone": "Asia/Kolkata"},
        "conferenceData": {
            "createRequest": {
                "conferenceSolutionKey": {"type": "hangoutsMeet"},
                "requestId": str(uuid.uuid4())
            }
        }
    }

    event = service.events().insert(
        calendarId=CALENDAR_ID,
        body=event,
        conferenceDataVersion=1
    ).execute()

    return event.get("hangoutLink")
