import secrets

token = secrets.token_urlsafe(32)

print("Temporary token:", token)
