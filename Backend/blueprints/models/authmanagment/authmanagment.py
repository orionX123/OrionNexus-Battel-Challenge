
class User:
    def __init__(self, id, email, google_id, username=None, full_name=None, avatar=None, is_google_user=True):
        self.id = id
        self.email = email
        self.google_id = google_id
        self.username = username or email.split('@')[0]
        self.full_name = full_name
        self.avatar = avatar
        self.is_google_user = is_google_user

    # Optional: make it behave like a dict
    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "username": self.username,
            "full_name": self.full_name,
            "avatar": self.avatar,
            "is_google_user": self.is_google_user
        }