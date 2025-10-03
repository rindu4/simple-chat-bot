print("Hello! I am ChatBot . Type 'bye' to end the chat.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("ChatBot: Hello! How can I help you today?")

    elif "your name" in user_input:
        print("ChatBot: I am a simple rule-based chatbot!")

    elif "how are you" in user_input:
        print("ChatBot: I'm just a program, but I'm doing great! How about you?")

    elif "help" in user_input:
        print("ChatBot: Sure! I can answer greetings, tell my name, or ask about my purpose.")

    elif "bye" in user_input:
        print("ChatBot: Goodbye! Have a nice day ")
        break

    else:
        print("ChatBot: Sorry, I didn't understand that. Can you rephrase?")
