
import io
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload


SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

PROJECT_DIR = Path(__file__).resolve().parent.parent
CREDENTIALS_FILE = PROJECT_DIR / "credentials.json"
TOKEN_FILE = PROJECT_DIR / "token.json"

DOWNLOAD_DIR = PROJECT_DIR / "data" / "drive_upload"

FOLDER_ID = "1l3buT3E4FqYctkl8z2az_YPj9hpwEupr"

SUPPORTED_MIME_TYPES = {
    "application/pdf": ".pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
    "text/plain": ".txt",
    # Export Google Docs as DOCX
    "application/vnd.google-apps.document": ".docx",
}


def authenticate():
    """Authenticate with Google Drive using desktop OAuth."""

    credentials = None

    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    if not credentials or not credentials.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE), SCOPES
        )
        credentials = flow.run_local_server(port=0)

    TOKEN_FILE.write_text(credentials.to_json())

    return build("drive", "v3", credentials=credentials)


def list_folder_files(service, folder_id):
    """List all files and folders directly inside a Drive folder."""

    files = []
    page_token = None

    while True:
        response = service.files().list(
            q=f"'{folder_id}' in parents and trashed = false",
            fields="nextPageToken, files(id, name, mimeType)",
            pageSize=100,
            pageToken=page_token,
            supportsAllDrives=True,
            includeItemsFromAllDrives=True,
        ).execute()

        files.extend(response.get("files", []))
        page_token = response.get("nextPageToken")

        if not page_token:
            break

    return files


def download_file(service, file_info, destination):
    """Download a supported Drive file to the local directory."""

    mime_type = file_info["mimeType"]
    file_id = file_info["id"]
    file_name = file_info["name"]

    if mime_type not in SUPPORTED_MIME_TYPES:
        print(f"Skipping unsupported file: {file_name}")
        return False

    extension = SUPPORTED_MIME_TYPES[mime_type]

    # Google Docs must be exported. Other supported files are downloaded.
    if mime_type == "application/vnd.google-apps.document":
        request = service.files().export_media(
            fileId=file_id,
            mimeType=(
                "application/vnd.openxmlformats-officedocument."
                "wordprocessingml.document"
            ),
        )
    else:
        request = service.files().get_media(fileId=file_id)

    destination.mkdir(parents=True, exist_ok=True)

    output_path = destination / f"{Path(file_name).stem}{extension}"

    # Avoid overwriting a different file with the same name.
    if output_path.exists():
        output_path = destination / (
            f"{Path(file_name).stem}_{file_id[:8]}{extension}"
        )

    with io.FileIO(output_path, "wb") as file_handle:
        downloader = MediaIoBaseDownload(file_handle, request)

        done = False
        while not done:
            _, done = downloader.next_chunk()

    print(f"Downloaded: {output_path.relative_to(DOWNLOAD_DIR)}")
    return True


def sync_folder(service, folder_id, local_path):
    """Recursively download supported files and subfolders."""

    files = list_folder_files(service, folder_id)
    downloaded = 0

    for file_info in files:
        name = file_info["name"]
        mime_type = file_info["mimeType"]

        if mime_type == "application/vnd.google-apps.folder":

            # Never download restricted or archived folders.
            if name.casefold() in {"restricted", "archive"}:
                print(f"Skipping excluded folder: {name}")
                continue

            child_path = local_path / name

            downloaded += sync_folder(
                service,
                file_info["id"],
                child_path
            )

        else:
            if download_file(service, file_info, local_path):
                downloaded += 1

    return downloaded



def sync_google_drive():
    """Authenticate and sync the configured Drive folder."""

    if not CREDENTIALS_FILE.exists():
        raise FileNotFoundError(
            "credentials.json was not found in the project root."
        )

    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    service = authenticate()

    print("Connecting to Google Drive...")
    print("Syncing configured folder...")

    downloaded = sync_folder(
        service,
        FOLDER_ID,
        DOWNLOAD_DIR
    )

    print("\nGoogle Drive sync completed.")
    print("Files downloaded:", downloaded)

    return downloaded


if __name__ == "__main__":
    sync_google_drive()
