from abc import ABC, abstractmethod


class BaseParser(ABC):
    name = "base"

    def __init__(self, client):
        self.client = client

    @abstractmethod
    def parse(self):
        pass

    def run(self):
        print(f"[{self.name}] start")
        data = self.parse()
        print(f"[{self.name}] done")
        return data