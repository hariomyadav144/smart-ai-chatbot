import random
from datetime import datetime

# Jokes
jokes = [
    "Why was the computer cold? Because it forgot to close Windows 😂",
    "Why is Python easy? Because it reads like English 😎",
    "Programmers hate bugs 🐛"
]

# Motivation lines
motivation = [
    "Consistency is the key to success 🔥",
    "Keep learning and keep growing 🚀",
    "Your future depends on your hard work 💪",
    "Small progress is still progress 🌟"
]

print("🤖 Smart AI Chatbot Started!")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower()

    # Hello
    if "hello" in user or "hi" in user:
        print("Bot: Hello 👋")

    # How are you
    elif "how are you" in user:
        print("Bot: I am fine 😊")

    # Bot name
    elif "your name" in user:
        print("Bot: I am Smart Python AI Bot 🤖")

    # Creator
    elif "who made you" in user or "creator" in user:
        print("Bot: Hariom created me using Python 😎")

    # Motivation
    elif "motivate" in user:
        print("Bot:", random.choice(motivation))

    # Joke
    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    # College
    elif "college" in user:
        print("Bot: College life is the best time to build skills 🚀")

    # Time
    elif "time" in user:
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)

    # Calculator Addition
    elif "+" in user:
        try:
            numbers = user.split("+")
            result = int(numbers[0]) + int(numbers[1])
            print("Bot: Answer =", result)
        except:
            print("Bot: Please enter numbers correctly.")

    # Bye
    elif user == "bye":
        print("Bot: Goodbye! Have an amazing day 👋")
        break

    # Default reply
    else:
        random_replies = [
            "That's interesting 😄",
            "Tell me more about that!",
            "Wow! That sounds cool 🚀",
            "I am still learning 🤖"
        ]

        print("Bot:", random.choice(random_replies))