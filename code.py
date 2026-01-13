def greet_user(name: str) -> str:
    """
    Returns a greeting message for the user.
    """
    return f"Hello, {name}! Welcome to GitHub 🚀"


def main():
    print("=== GitHub Python Demo ===")
    name = input("Enter your name: ")
    message = greet_user(name)
    print(message)


if __name__ == "__main__":
    main()
