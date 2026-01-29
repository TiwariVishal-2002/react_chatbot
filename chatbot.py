def chatbot():
    print("Hello! I'm a simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ")

        if user_input.lower() == 'bye':
            print("Chatbot: Goodbye!")
            break
        elif "hello" in user_input.lower() or "hi" in user_input.lower():
            print("Chatbot: Hello there!")
        elif "how are you" in user_input.lower():
            print("Chatbot: I'm doing well, thank you! How about you?")
        elif "good" in user_input.lower() or "fine" in user_input.lower():
            print("Chatbot: That's great to hear!")
        else:
            print("Chatbot: I'm not sure I understand. Can you rephrase that?")

if __name__ == "__main__":
    chatbot()