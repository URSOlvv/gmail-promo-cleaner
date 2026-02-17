from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import os

SCOPES = ["https://mail.google.com/"]

def login():
    if os.path.exists('token.json'):
        return Credentials.from_authorized_user_file('token.json', SCOPES)

    flow = InstalledAppFlow.from_client_secrets_file(
        'credentials.json', SCOPES
    )
    creds = flow.run_local_server(port=0)

    with open('token.json', 'w') as token:
        token.write(creds.to_json())

    return creds

def apagar_promocoes():
    service = build('gmail', 'v1', credentials=login())

    while True:
        result = service.users().messages().list(
            userId='me',
            q='category:promotions',
            maxResults=500
        ).execute()

        msgs = result.get('messages', [])
        if not msgs:
            print("✅ Acabou. Nenhum email de promoção sobrando.")
            break

        ids = [m['id'] for m in msgs]

        service.users().messages().batchDelete(
            userId='me',
            body={'ids': ids}
        ).execute()

        print(f"🗑️ Apaguei {len(ids)} emails...")

apagar_promocoes()