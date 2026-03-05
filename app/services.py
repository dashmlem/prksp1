from .database import fetch_message

def get_message():
    data = fetch_message()
    return data