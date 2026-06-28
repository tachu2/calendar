import glob
import os

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
TOKEN_PATH = "token.json"


def build_service():
    creds = _load_credentials()
    return build("calendar", "v3", credentials=creds)


def _load_credentials() -> Credentials:
    creds = None
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError:
                # リフレッシュトークンが失効/取り消しされている場合は
                # 古い token.json を破棄して再認証する
                if os.path.exists(TOKEN_PATH):
                    os.remove(TOKEN_PATH)
                creds = _run_auth_flow()
        else:
            creds = _run_auth_flow()
        with open(TOKEN_PATH, "w") as f:
            f.write(creds.to_json())

    return creds


def _run_auth_flow() -> Credentials:
    secret_files = glob.glob("client_secret_*.json")
    if not secret_files:
        raise FileNotFoundError("client_secret_*.json が見つかりません")
    flow = InstalledAppFlow.from_client_secrets_file(secret_files[0], SCOPES)
    return flow.run_local_server(port=0)
