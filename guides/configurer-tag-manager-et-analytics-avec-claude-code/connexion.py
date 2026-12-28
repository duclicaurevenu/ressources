import pathlib, sys
from google_auth_oauthlib.flow import InstalledAppFlow

ACCES = {
    "lecture": "https://www.googleapis.com/auth/tagmanager.readonly",
    "modification": "https://www.googleapis.com/auth/tagmanager.edit.containers",
}
dossier = pathlib.Path.home() / ".config" / "suivi-google"
demande = InstalledAppFlow.from_client_secrets_file(
    str(dossier / "client.json"), [ACCES[sys.argv[1]]])
acces = demande.run_local_server(port=0)

fichier = dossier / "tag-manager.json"
fichier.touch(mode=0o600)
fichier.write_text(acces.to_json())
print("Accès enregistré :", sys.argv[1])
