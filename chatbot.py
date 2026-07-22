def chatbot():
    print("=" * 45)
    print("🤖 Welcome to Python ChatBot!")
    print("Type 'bye' or 'exit' to end the chat.")
    print("=" * 45)

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello":
            print("Bot: Hello! Nice to meet you. 😊")

        elif user == "hi":
            print("Bot: Hi there! 👋")

        elif user == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        elif user == "what is your name":
            print("Bot: My name is Python ChatBot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "what can you do":
            print("Bot: I can answer simple questions and have a basic conversation.")

        elif user == "good morning":
            print("Bot: Good Morning! Have a wonderful day! ☀️")

        elif user == "good afternoon":
            print("Bot: Good Afternoon! 😊")

        elif user == "good evening":
            print("Bot: Good Evening! Hope you're doing well!")

        elif user == "thank you":
            print("Bot: You're welcome! 😄")

        elif user == "help":
            print("Bot: Try saying:")
            print("     hello")
            print("     hi")
            print("     how are you")
            print("     what is your name")
            print("     who created you")
            print("     what can you do")
            print("     good morning")
            print("     good afternoon")
            print("     good evening")
            print("     thank you")
            print("     bye")

        elif user == "bye" or user == "exit":
            print("Bot: Goodbye! Have a great day! 👋")
            break

        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see what I can do.")

chatbot()