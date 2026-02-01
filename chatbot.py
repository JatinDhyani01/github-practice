print("Hello! I am your chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you?")

    elif "name" in user_input:
        print("Bot: I am a rule-based chatbot.")

    elif "how are you" in user_input:
        print("Bot: I am fine, thank you!")

    elif "bye" in user_input:
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
