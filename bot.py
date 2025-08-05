# bot.py

from nltk.chat.util import Chat, reflections
from training_data import pairs

def main():
    print("🤖 Hello! I'm your chatbot. Type 'quit' to exit.")
    chatbot = Chat(pairs, reflections)
    chatbot.converse()

if __name__ == "__main__":
    main()
