import requests


class HttpClient:
    def __init__(self, headers=None):
        self.session = requests.Session()
        self.session.headers.update(headers or {})

    def get(self, url, **kwargs):
        r = self.session.get(url, timeout=15, **kwargs)
        r.raise_for_status()
        return r