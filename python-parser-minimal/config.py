import os


class Config:
    USER_AGENT = os.getenv("USER_AGENT", "Mozilla/5.0")
    PROXY = os.getenv("PROXY", None)