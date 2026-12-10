# Basic rule-based chatbot

def get_reply(user_text):
    
    if user_text == "hello" or user_text == "hi":
        return "Hi!"
    elif user_text == "how are you":
        return "I'm fine, thanks!"
    elif user_text == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."


def main():
    print("Hello! I am a simple chatbot.")
    print("You can say: hello, how are you, or bye\n")

    while True:
        user_text = input("You: ")


        user_text = user_text.lower().strip()

        reply = get_reply(user_text)
        print("Bot:", reply)

        if user_text == "bye":
            break


main()