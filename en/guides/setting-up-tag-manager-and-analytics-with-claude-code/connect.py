import pathlib, sys
from google_auth_oauthlib.flow import InstalledAppFlow

ACCESS = {
    "read": "https://www.googleapis.com/auth/tagmanager.readonly",
    "edit": "https://www.googleapis.com/auth/tagmanager.edit.containers",
}
folder = pathlib.Path.home() / ".config" / "google-tracking"
request = InstalledAppFlow.from_client_secrets_file(
    str(folder / "client.json"), [ACCESS[sys.argv[1]]])
access = request.run_local_server(port=0)

file = folder / "tag-manager.json"
file.touch(mode=0o600)
file.write_text(access.to_json())
print("Access saved:", sys.argv[1])
