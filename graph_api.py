import requests

GRAPH_URL = "https://graph.microsoft.com/v1.0"

def get_profile(token: str):
    res = requests.get(
        f"{GRAPH_URL}/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    return res.json()

def get_inbox(token: str, top: int = 5):
    url = (
        f"{GRAPH_URL}/me/mailFolders/inbox/messages"
        f"?$top={top}&$select=from,subject,bodyPreview"
    )
    res = requests.get(url, headers={"Authorization": f"Bearer {token}"})
    data = res.json()

    if "value" not in data:
        raise Exception(f"Något gick fel: {data}")

    mails = []
    for msg in data["value"]:
        subject = msg.get("subject", "").replace('"', "'")
        body = msg.get("bodyPreview", "").replace('"', "'")
        sender = msg.get("from", {}).get("emailAddress", {}).get("name", "").replace('"', "'")

        mails.append(f'{{subject="{subject}", body="{body}", sender="{sender}"}}')

    return mails

def send_mail(token: str, to: str, subject: str, body: str):
    url = f"{GRAPH_URL}/me/sendMail"
    payload = {
        "message": {
            "subject": subject,
            "body": {
                "contentType": "Text",
                "content": body
            },
            "toRecipients": [
                {"emailAddress": {"address": to}}
            ]
        }
    }
    res = requests.post(url, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }, json=payload)

    if res.status_code == 202:
        print(f"📨 Mail skickat till {to}!")
    else:
        raise Exception(f"Misslyckades att skicka: {res.status_code}, {res.text}")
