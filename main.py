# any information i find new is written in #
from textblob import TextBlob
import colorama
from colorama import Fore,Style
import sys
import time
colorama.init(autoreset=True)
user_name = ""
conversation_history = []
positive_count = 0
negative_count = 0
neutral_count = 0
def show_processing_animation():
    print(f"{Fore.CYAN}Please wait while I gather the sentiment clues", end="")
    for i in range(3):
        time.sleep(0.5)#pauses the program dor half a second
        print("...", end="")#does not allow the program to move to the next line
        sys.stdout.flush()#can force the program to show the results immediatly
def analyze_sentiment(text):
    """Analyzing the sentiment of the input text using Textblob.
    -positive: Polarity>0.25
    -neutral: Polarity between -0.25 and 0.25
    -negative: polarity<-0.25
    """#triple"" allows programers to explain the function in more than one line
    global positive_count, negative_count,neutral_count
    try:
        blob = TextBlob(text)
        sentiment = blob.sentiment.polarity
        conversation_history.append(text)
        if sentiment > 0.75:
            positive_count += 1
            return f"\n{Fore.GREEN}✨😁Extreme positivity detected,Agent{user_name}!(Score:{sentiment:.2f})"
        elif 0.25 < sentiment <= 0.75:
            positive_count += 1
            return f"\n{Fore.GREEN}😊❤️positivity detected Agent{user_name}! (Score:{sentiment:.2f})"
        elif -0.25 <= sentiment <= 0.25:
            neutral_count += 1
            return f"\n{Fore.YELLOW}😐 Neutral sentiment detected."
        elif -0.75 <= sentiment < -0.25:
            negative_count += 1
            return f"\n{Fore.RED}💔😔 negative sentiment detected,Agent{user_name}.(Score:{sentiment:.2f})" 
    except Exception as e:
        return f"{Fore.RED}Error during analyzing sentiment: {str(e)}"
def execute_command(command):
    """
    Executes predefined commands:
    - 'summary': Displays sentiment statistics
    - 'reset': Clears conversation history and counters
    - 'history': Shows all user inputs
    - 'help': Lists available commands
    """
    global conversation_history,positive_count,negative_count,neutral_count
    if command == "summary":
        return (f"{Fore.CYAN}🕵🏾‍♀️ mission report:\n"
                f"{Fore.GREEN}Positive messages detcted: {positive_count}\n"
                f"{Fore.RED}Negative messages detected:{negative_count}\n"
                f"{Fore.YELLOW}neutral messages detected: {neutral_count}")
    elif command == "reset":
        conversation_history.clear()
        positive_count = negative_count = neutral_count = 0
        return f"{Fore.CYAN}🕵🏾‍♀️ Mission reset! all data has been cleared."
    elif command == "history":
        return "\n" .join([f"{Fore.CYAN}Message {i+1}: {msg}" for i, msg in enumerate(conversation_history)]) \
        if conversation_history else f"{Fore.YELLOW}No conversation history available."
    elif command == "help":
        return (f"{Fore.CYAN}🔍 Available commands:\n"
                f"- Type any sentence to analyze its sentiment.\n"
                f"- Type 'summary' to get a mission report on analyzed sentiments.\n"
                f"- Type 'reset' to clear all mission data and start fresh.\n"
                f"- Type 'history' to view all previous messages and analyses.\n"
                f"- Type 'exit' to conclude your mission and leave the chat.")
    else:
        return f"{Fore.RED}Unknown command. Type 'help' for a list of commands."
def get_valid_name():
    """
    Continuosly prompts the user until they enter a valid name only containing alphabetical characters
    """
    while True:
        name = input("What's your name?").strip()
        if name and name.isalpha():
            return name
        else:
            print(f"{Fore.RED}Please enter a valid name with only alphabetical letters")
def save_sentiment():
    global user_name, positive_count, negative_count, neutral_count
    filename = f"{user_name}_sentiment analysis.txt"
    with open(filename,"w") as file:
        file.write(f"Sentiment Analysis for Agent {user_name}\n")
        file.write(f"Positive Sentiments: {positive_count}\n")
        file.write(f"Negative Sentiments: {negative_count}\n")
        file.write(f"Neutral Sentiments: {neutral_count}\n")
        file.write(f"\nConversation History:\n")
        for idx, sentence in enumerate(conversation_history):
            file.write(f"{idx + 1}. {sentence}\n")
    for idx, sentence in enumerate(conversation_history):
        file.write(f"{idx +1}. {sentence}\n")

    print(f"{Fore.CYAN}Sentiment analysis report saved as {filename}.")
def sentiment_chat():
    print(f"{Fore.CYAN}{Style.BRIGHT}🕵️ Welcome to Sentiment Spy! Your personal emotion detective is here. 🎉")
    global user_name
    user_name = get_valid_name()
    print(f"\n{Fore.CYAN}Nice to meet you, Agent {user_name}! Type your sentences to analyze emotions. Type 'help' for options.")
    
    while True:
        user_input = input(f"\n{Fore.MAGENTA}{Style.BRIGHT}Agent {user_name}: {Style.RESET_ALL}").strip()

        if not user_input:
            print(f"{Fore.RED}Please enter a non-empty message or type 'help' for available commands.")
            continue

        if user_input.lower() == 'exit':
           print(f"\n{Fore.BLUE}Mission comlete! Farewell agent {user_name}")

           print(execute_command("summary"))

           save_sentiment()

           break
        elif user_input.lower()in["summary", "reset", "history", "help"]:
            print(execute_command(user_input.lower()))
        else:
            show_processing_animation()
            result=analyze_sentiment(user_input)
            print(result)
if __name__ == "__main__":
    sentiment_chat()