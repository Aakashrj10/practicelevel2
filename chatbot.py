# A simple chatbot that responds to user input

import random
import time

# Predefined responses

responses = {
    "hi": ["Hello!","Hey there!","Hi! How can I help you?"],
    "how are you": ["I'm doing great, thanks!","All good - what about you?","I"],
    "what is your name": ["I'm ChatBot, your virtual assistant.","you can call me Chatbot"],
    "bye": ["Goodbye!", "see ya Later!", "Take Care" ]

}

# Greetings
print("I'm your Chatbot assistant, type 'bye' to exit\n")

while True:

    user_inputs = input("You: ").lower().strip()

    if user_inputs == "Bye":
        print("PyBot: ",random.choices(responses["bye"]))
        break

    Found = False

    for Key in responses:
        if Key in user_inputs:
            print("PyBot: ",random.choices(responses[Key]))
            Found = True
            break

    if not Found:
        print("PyBot: Hmm i don't understand that yet")

time.sleep(0.5)

