from parsers.base import BaseParser


class ExampleParser(BaseParser):
    name = "example"

    def parse(self):
        r = self.client.get("https://httpbin.org/json")
        return r.json()