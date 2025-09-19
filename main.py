from auth import get_token
from graph_api import get_profile, get_inbox

if __name__ == "__main__":
    token = get_token()

    # Profil
    profile = get_profile(token)
    print("\n👤 Profil:", profile)

    # Inbox
    mails = get_inbox(token, top=5)
    print("\n📧 Senaste 5 mejlen:")
    for m in mails:
        print(m)
