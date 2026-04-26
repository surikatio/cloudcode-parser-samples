import sys
from core.http import HttpClient
from parsers.example import ExampleParser

PARSERS = {
    "example": ExampleParser
}


def main():
    if len(sys.argv) < 2:
        print("Usage: python run.py example")
        return

    name = sys.argv[1]

    parser_cls = PARSERS.get(name)
    if not parser_cls:
        print("Parser not found")
        return

    client = HttpClient()

    parser = parser_cls(client)
    result = parser.run()

    print(result)


if __name__ == "__main__":
    main()