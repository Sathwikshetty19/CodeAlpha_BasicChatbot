def get_reply(message):
    message = message.lower().strip(" !?.")

    if message in ("hello", "hi", "hey"):
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple rule-based chatbot."
    elif message == "help":
        return "Try: hello, how are you, what is your name, bye"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand. Type 'help' for options."


def chat():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        reply = get_reply(input("You: "))
        print("Chatbot:", reply)
        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    chat()
