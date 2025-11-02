import random
from colorama import Fore, Style, init


init(autoreset=True)

music_data = {
    "happy": ["Happy – Pharrell Williams", "Best Day of My Life – American Authors", "Can’t Stop the Feeling – Justin Timberlake"],
    "sad": ["Someone Like You – Adele", "Let Her Go – Passenger", "Fix You – Coldplay"],
    "relax": ["Weightless – Marconi Union", "Sunset Lover – Petit Biscuit", "Bloom – The Paper Kites"],
    "study": ["Lofi Beats – Chillhop Music", "Rain Sounds – Relaxing White Noise", "Cafe Jazz – BGM"],
    "love": ["Perfect – Ed Sheeran", "All of Me – John Legend", "Just the Way You Are – Bruno Mars"],
    "rock": ["Bohemian Rhapsody – Queen", "Smells Like Teen Spirit – Nirvana", "Hotel California – Eagles"]
}

motivational_quotes = [
    "Music can change the world because it can change people.",
    "Where words fail, music speaks.",
    "One good thing about music — when it hits you, you feel no pain.",
    "Let the rhythm of your heart be your greatest song.",
]


def show_menu():
    print(Fore.CYAN + "\n==============================")
    print(Fore.CYAN + "🎵  Welcome to the Music Recommender Bot 🎵")
    print(Fore.CYAN + "==============================")
    print(Fore.YELLOW + "\nOptions:")
    print(Fore.GREEN + "1. Get song by mood")
    print(Fore.GREEN + "2. Get random motivational quote")
    print(Fore.GREEN + "3. Chat freely with the bot")
    print(Fore.RED + "4. Exit\n")

def recommend_by_mood():
    mood = input(Fore.YELLOW + "Enter your mood (happy, sad, relax, study, love, rock): ").lower()
    if mood in music_data:
        print(Fore.MAGENTA + f"\n🎶 Recommended songs for '{mood}' mood:")
        for song in random.sample(music_data[mood], k=2):
            print(Fore.CYAN + "  - " + song)
    else:
        print(Fore.RED + "Sorry, I don’t have songs for that mood yet.")

def random_quote():
    print(Fore.MAGENTA + "\n💭 " + random.choice(motivational_quotes))

def chat_freely():
    print(Fore.CYAN + "\nBot: You can chat with me! Type 'back' to return to the menu.\n")
    
    responses = {
        "music": [
            "Music heals the soul 🎶",
            "Can’t live without music, right?",
            "What kind of music do you enjoy the most?"
        ],
        "happy": [
            "I love happy vibes! Let me suggest something upbeat 🎵",
            "Feeling good? Here’s a happy tune for you:",
            "Yay! Happiness and music make a great combo!"
        ],
        "sad": [
            "It’s okay to feel sad sometimes 💙 Want me to play something soothing?",
            "Here’s something calm to match your mood.",
            "Music can help you heal. Would you like a sad song recommendation?"
        ],
        "motivation": [
            "Keep going! You’re doing great 💪",
            "Every day’s a new chance — don’t give up!",
            "Music and motivation go hand in hand 🎧"
        ],
        "default": [
            "That’s interesting! Tell me more 😊",
            "I’m listening 🎵 What else would you like to talk about?",
            "Hmm, sounds cool! Do you want a music suggestion?"
        ]
    }

    while True:
        query = input(Fore.YELLOW + "You: ").lower().strip()

        if query == "back":
            print(Fore.CYAN + "Bot: Going back to main menu... 🎶\n")
            break
        
        
        elif "music" in query:
            print(Fore.GREEN + "Bot: " + random.choice(responses["music"]))
        elif "happy" in query:
            print(Fore.MAGENTA + "Bot: " + random.choice(responses["happy"]))
            recommend_by_mood()
        elif "sad" in query:
            print(Fore.CYAN + "Bot: " + random.choice(responses["sad"]))
            recommend_by_mood()
        elif "motivation" in query or "quote" in query:
            print(Fore.GREEN + "Bot: " + random.choice(responses["motivation"]))
            random_quote()
        else:
            print(Fore.YELLOW + "Bot: " + random.choice(responses["default"]))

while True:
    show_menu()
    choice = input(Fore.YELLOW + "Enter your choice (1-4): ").strip()

    if choice == "1":
        recommend_by_mood()
    elif choice == "2":
        random_quote()
    elif choice == "3":
        chat_freely()
    elif choice == "4":
        print(Fore.CYAN + "\n🎧 Goodbye! Keep the music playing! 🎶")
        break
    else:
        print(Fore.RED + "Invalid choice. Try again.")
