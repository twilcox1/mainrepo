def convert(text):
    """Replaces emoticons with corresponding emoji."""
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text


def main():
    """Prompts user for input, converts emoticons, and prints result."""
    user_input = input("Enter a message: ")
    print(convert(user_input))


if __name__ == "__main__":
    main()
