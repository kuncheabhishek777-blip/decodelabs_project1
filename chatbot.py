
responses = {
 # --- Greetings ---
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! What can I do for you?",
    "hey": "Hey! Good to see you.",
    "good morning": "Good morning! Hope your day is off to a great start.",
    "good afternoon": "Good afternoon! How's it going?",
    "good evening": "Good evening! How can I help?",
    "whats up": "Not much, just running on if-else logic. What's up with you?",
    "yo": "Yo! What can I help you with?",
 
    # --- Small talk / feelings ---
    "how are you": "I'm just a bunch of if-else logic, but I'm doing great!",
    "how are you doing": "Doing well, thanks for asking! How about you?",
    "how is it going": "It's going smoothly, no bugs today!",
    "are you ok": "I'm running fine, thanks for checking.",
    "i am fine": "Glad to hear that!",
    "i am good": "Awesome, that's great to hear.",
    "i am not good": "Sorry to hear that. I hope things get better soon.",
    "i am sad": "I'm sorry you're feeling down. Talking to someone you trust can help.",
    "i am happy": "That's wonderful! Happiness looks good on you.",
    "i am tired": "Make sure to get some rest when you can.",
    "i am bored": "Try asking me for a joke or fun fact!",
 
    # --- Bot identity ---
    "what is your name": "I'm RuleBot, a simple rule-based chatbot built at DecodeLabs.",
    "who are you": "I'm RuleBot — a rule-based AI chatbot, no machine learning here!",
    "what are you": "I'm a program that matches your input against a set of predefined rules.",
    "are you a robot": "In a sense, yes — I'm a piece of software following logical rules.",
    "are you human": "Nope, I'm 100% code.",
    "are you real": "I'm real code, running real logic, giving you real (rule-based) answers.",
    "are you alive": "Not alive, but definitely running!",
    "who made you": "I was built as part of the DecodeLabs AI internship, Project 1.",
    "who created you": "An AI Engineering intern at DecodeLabs built me for Project 1.",
 
    # --- Capabilities ---
    "what can you do": "I can respond to a set of predefined greetings, questions, and commands. Try 'help'!",
    "what do you do": "I match your input against known phrases and give a fitting response.",
    "help": "You can say things like: hello, how are you, what is your name, joke, fact, time, bye.",
    "commands": "Try: hello, bye, help, joke, fact, thanks, what is your name.",
    "can you help me": "Sure, tell me what you need and I'll do my best within my rules!",
    "can you talk": "Yes, but only using my predefined set of responses.",
    "do you understand me": "I understand exact phrases I was trained with. Anything else, I may not catch.",
    "do you learn": "No, I don't learn — I'm rule-based, not a machine learning model.",
    "are you smart": "I'm as smart as the rules I was given — no more, no less.",
    "are you ai": "I'm a very basic form of AI — rule-based, not generative.",
 
    # --- Gratitude / politeness ---
    "thanks": "You're welcome!",
    "thank you": "Anytime! Happy to help.",
    "thank you so much": "You're very welcome!",
    "appreciate it": "No problem at all!",
    "sorry": "No worries at all!",
    "please": "Sure thing, go ahead.",
 
    # --- Farewells / exit ---
    "bye": "Goodbye! Have a great day.",
    "goodbye": "Goodbye! Take care.",
    "see you": "See you later!",
    "see you later": "Catch you later!",
    "exit": "Session ended. See you next time!",
    "quit": "Exiting chatbot. Goodbye!",
    "good night": "Good night! Sleep well.",
 
    # --- Fun / extras ---
    "joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "tell me a joke": "Why did the developer go broke? Because they used up all their cache!",
    "fact": "Fun fact: the first computer bug was an actual moth stuck in a relay in 1947.",
    "tell me a fact": "Fun fact: Python was named after Monty Python, not the snake!",
    "sing a song": "I'd rather not — my singing is just print statements.",
    "what is ai": "AI stands for Artificial Intelligence — machines simulating human-like decision making.",
    "what is python": "Python is a popular, readable programming language often used for AI and data science.",
    "what is a chatbot": "A chatbot is a program designed to simulate conversation with users.",
    "what is machine learning": "Machine learning lets systems learn patterns from data, instead of following fixed rules like me.",
 
    # --- Utility-style (static/demo answers) ---
    "what time is it": "I don't have a live clock, but you can check your system time!",
    "what is the date": "I don't track real dates, but your device clock will know!",
    "where are you": "I live inside this Python script, running wherever it's executed.",
    "what is your purpose": "My purpose is to demonstrate rule-based logic and control flow for Project 1.",
    "why were you made": "To help you learn control flow, decision-making logic, and basic AI concepts.",
 
    # --- Feedback ---
    "you are cool": "Thanks! I try my best with if-else logic.",
    "you are smart": "Thanks, but I'm only as smart as my rules.",
    "you are dumb": "Fair — I only know what I've been told!",
    "i love you": "That's sweet, but I'm just code — glad I could help though!",
    "good job": "Thank you! Glad I could assist.",
    "well done": "Appreciate that!"
}

EXIT_COMMANDS = { "exit", "quit"}

FALLBACK_RESPONSE = "I do not understand. Type 'help' to see what I can respond to."


def sanitize_input(raw_input: str) -> str:
    return raw_input.lower().strip()


def get_response(user_input: str) -> str:
    return responses.get(user_input, FALLBACK_RESPONSE)


def run_chatbot():
    print("RuleBot: Hello! I'm your rule-based AI chatbot. (type 'bye' to exit)")

    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize_input(raw_input_text)

        if clean_input in EXIT_COMMANDS:
            print(f"RuleBot: {get_response(clean_input)}")
            break

        reply = get_response(clean_input)
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    run_chatbot()
