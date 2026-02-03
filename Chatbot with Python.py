
"""Creating a simple conversational chatbot by setting up a dialog engine and training it using predefined English language datasets.
Enabling interactive communication through the terminal by continuously accepting user input and generating appropriate responses
based on learned conversations.
"""

# Importing required libraries for chatbot creation
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer


# Creating a chatbot object with basic settings
def create_chatbot():
    # Creating the chatbot with a name and logic adapter
    chatbot = ChatBot(
        name="SimpleBot",
        read_only=False,
        logic_adapters=[
            {
                "import_path": "chatterbot.logic.BestMatch"
            }
        ]
    )
    # Returning the created chatbot
    return chatbot


# Training the chatbot using English data
def train_chatbot(chatbot):
    # Creating a trainer for the chatbot
    trainer = ChatterBotCorpusTrainer(chatbot)
    # Training the chatbot with general English data
    trainer.train("chatterbot.corpus.english")
    # Training the chatbot with greeting messages
    trainer.train("chatterbot.corpus.english.greetings")
    # Training the chatbot with conversation data
    trainer.train("chatterbot.corpus.english.conversations")


# Starting the chat process in terminal
def start_chat(chatbot):
    # Displaying a message to start the chat
    print("Chatbot is ready. Type 'exit' to end the conversation.\n")
    # Running the chat until exit is typed
    while True:
        # Taking input from the user
        user_input = input("user: ")
        # Checking if the user wants to exit
        if user_input.lower() == "exit":
            print("bot: Goodbye! Have a great day.")
            break
        # Getting a response from the chatbot
        bot_response = chatbot.get_response(user_input)
        # Displaying the chatbot response
        print("bot:", bot_response)


# Running all chatbot steps
def main():
    # Creating the chatbot
    chatbot = create_chatbot()
    # Training the chatbot
    train_chatbot(chatbot)
    # Starting the chat
    start_chat(chatbot)


# Calling the main function to start the program
if __name__ == "__main__":
    main()
