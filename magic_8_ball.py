Pythonimport random

# List of 20 classic Magic 8-Ball responses
responses = [
    "It is certain ✨",
    "It is decidedly so 🌟",
    "Without a doubt ✅",
    "Yes definitely 👍",
    "You may rely on it 🔒",
    "As I see it, yes 👀",
    "Most likely 🌟",
    "Outlook good ☀️",
    "Yes 😊",
    "Signs point to yes 📈",
    "Reply hazy, try again 🔮",
    "Ask again later ⏳",
    "Better not tell you now 🤫",
    "Cannot predict now 🌫️",
    "Concentrate and ask again 🧠",
    "Don't count on it ❌",
    "My reply is no 🚫",
    "My sources say no 📰",
    "Outlook not so good ☁️",
    "Very doubtful 🤨"
]

print("Welcome to the Magic 8-Ball! 🔮")
print("Ask a yes/no question (or type 'quit' to exit)\n")

while True:
    question = input("Ask the Magic 8-Ball a question: ")
    
    if question.strip().lower() == "quit":
        print("Thanks for playing! See you soon 👋")
        break
    
    if question.strip() == "":
        print("You gotta ask something, bro!\n")
        continue
    
    # Get random response
    answer = random.choice(responses)
    print(answer)
    print()  # blank line for clean look