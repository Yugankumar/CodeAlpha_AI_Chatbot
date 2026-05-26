responses = {

    "hello": "Hello! Welcome to CodeAlpha Chatbot.",

    "hi": "Hi there! How can I help you?",

    "how are you": "I'm doing great!",

    "what is your name": "I'm an AI Chatbot created for CodeAlpha internship.",

    "python": "Python is a powerful programming language.",

    "cloud computing": "Cloud computing provides services over the internet.",

    "bye": "Goodbye! Have a nice day."

}

def get_response(user_input):

    user_input = user_input.lower()

    return responses.get(
        user_input,
        "Sorry, I don't understand that."
    )