# chatbot.py
# Rule-Based Chatbot using if-else

print("Welcome to the Rule-Based Chatbot!")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello"]:
        print("Bot: Hello! How can I help you today?")
    elif "how are you" in user_input:
        print("Bot: I'm just a chatbot, but I'm doing great! Thanks for asking.")
    elif "your name" in user_input:
        print("Bot: I'm RuleBot, your simple chatbot assistant.")
    elif "bye" in user_input:
        print("Bot: Goodbye! Have a nice day!")
        break
    else:
        print("Bot: Sorry, I don't understand that. Can you rephrase?")
