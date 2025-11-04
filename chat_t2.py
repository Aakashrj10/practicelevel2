
def chatbot():
    print("I'm your ChatBot assistant, type 'bye' to exit \n")

    while True:
        user_input = input("You: ").lower()

        if "hello" in user_input or "hi" in user_input:
            print("ChatBot:  Hi there how are you")
        elif "what is your name" in user_input:
            print("ChatBot: I'm PyBot your chat assistant")
        elif "how are you" in user_input:
            print("I'm a bunch of code,I'm doin great")
        elif "bye" in user_input:
            print("Goodbye, See ya later")
            break

        else:
            print("I'm not trained on that yet")

if __name__ == "__main__":
    chatbot()
        