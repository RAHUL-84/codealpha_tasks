def chatbot():
    print("🤖 Simple Chatbot Started (type 'exit' to stop)\n")

    while True:
        user = input("You: ").lower()

        if user == "exit":
            print("Bot: Goodbye! Have a nice day 👋")
            break

        elif user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "bye":
            print("Bot: Goodbye!")

        elif user == "what is your name":
            print("Bot: I am a Python chatbot.")

        elif user == "what can you do":
            print("Bot: I can chat with you using simple rules.")

        else:
            print("Bot: Sorry, I don't understand that.")

# Run chatbot
chatbot()