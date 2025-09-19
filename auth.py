import msal

# Din app info
CLIENT_ID = "181d9ad6-dc7c-4476-842e-015a3ac307fe"
TENANT_ID = "consumers"   # viktigt för Outlook/Hotmail

SCOPES = ["User.Read", "Mail.ReadWrite", "Mail.Send"]

def get_token():
    app = msal.PublicClientApplication(
        CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}"
    )

    flow = app.initiate_device_flow(scopes=SCOPES)
    if "user_code" not in flow:
        raise Exception("Kunde inte initiera device flow: %s" % flow)

    print(flow["message"])  # -> gå till https://microsoft.com/devicelogin och klistra in koden
    result = app.acquire_token_by_device_flow(flow)

    if "access_token" in result:
        print("✅ Token hämtad!")
        return result["access_token"]
    else:
        raise Exception("Token misslyckades: %s" % result)
