def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower().strip()
        
        if user_input == "hello":
            print("🤖 Chatbot: Hi!")
        elif user_input == "how are you":
            print("🤖 Chatbot: I'm fine, thanks! How about you?")
        elif user_input == "bye":
            print("🤖 Chatbot: Goodbye! Have a great day!")
            break
        elif user_input == "i am fine" or user_input == "i'm fine":
            print("🤖 Chatbot: Glad to hear that!")
        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

# Run the chatbot
if __name__ == "__main__":
    chatbot()
