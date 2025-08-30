import datetime
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
llm3 = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)
SCOPES = ["https://www.googleapis.com/auth/calendar"]
from langchain_google_genai import ChatGoogleGenerativeAI

def main():
  """Shows basic usage of the Google Calendar API.

  Prints the start and name of the next 10 events on the user's calendar.
  """
  creds = None

  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    
    with open("token.json", "w") as token:
      token.write(creds.to_json())
     
    try:
        service = build('calendar', 'v3', credentials=creds) 
        event = {
            'summary': "Sample Event",
            'location': "Virtual",
            'description': "This is a test event.",
            'start': {
                'dateTime': "2024-12-20T10:00:00",  
                'timeZone': 'America/Los_Angeles',
            },
            'end': {
                'dateTime': "2024-12-20T11:00:00",  
                'timeZone': 'America/Los_Angeles',
            },
            'attendees': [
                {'email': 'example@example.com'},  
            ],
            'reminders': {
                'useDefault': True, 
            },
        }
        event = service.events().insert(calendarId='primary', body=event).execute()
        print(f'Event created: {event.get("htmlLink")}')
    
    except HttpError as error:
        print(f"An error occurred: {error}")

if __name__ == "__main__":
  main()
  
  
  
  