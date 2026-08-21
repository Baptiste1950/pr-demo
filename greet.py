import sys


def greet(name: str) -> str:
    return f"Bonjour, {name} ! Bienvenue sur GitHub."


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "monde"
    print(greet(name))
