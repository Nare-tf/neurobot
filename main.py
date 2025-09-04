import time
import random
from chatbot import NeuroBot
from utils import clear_screen, typing_effect, get_user_input

def main():
    clear_screen()
    bot = NeuroBot()
    bot.welcome()
    
    print("Type 'help' for commands, 'quit' to exit, or just start chatting!")
    print("=" * 60)
    
    while True:
        user_input = get_user_input()
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            bot.goodbye()
            break
        elif user_input.lower() == 'help':
            bot.show_help()
        elif user_input.lower() == 'mood':
            bot.mood_check()
        elif user_input.lower() == 'stats':
            bot.show_stats()
        else:
            bot.respond(user_input)
        
        time.sleep(0.5)

if __name__ == "__main__":
    main()
