import random

print("Chatbot: Hello!I'm your interactive chatbot.")
name=input("Chatbot: What is your name?\n You:")
print(f"Chatbot:Nice to meet you{name}!!")
age=input("Chatbot:How old are you?\n You:")

try:
    age_num=int(age)
    if age_num<18:
        print("Chatbot:You're young and full of energy!!")
    elif age_num<40:
        print("Chatbot:Great age to build big things!!")
    else:
        print("Chatbot:Experience is power!!")
except:
    print("Chatbot:Age is just a number anyway")
    
interest=input("Chatbot:What are you interested in?(Coding/music/games/others)\nYou:").lower()
if "coding" in interest:
           print("Chatbot:Awesome:Python is a great choice")        
elif "music" in interest:
           print("Chatbot:Music keeps the mind creative")
elif "games" in interest:
           print("Chatbot:Games are fun!Strategy or action?")
else:
           print("Chatbot:That sounds interesting!!")
print("\n Chatbot:You can now chat with me.Type 'bye' to exit.\n")

while True:
    msg=input("You: ").lower()
    if msg=="bye":
        print(f"Chatbot: Good bye{name}.Have a great day!!")
        break
    elif "how are you" in msg:
        print("Chatbot:",randomm.choice(["I'm doing great!","All systems running smoothly!","Feeling chatty today!"]))
    elif "your name"in msg:
        print("Chatbot:I'm pyInteractivebot!")
    elif "my name"in msg:
        print(f"Chatbot:Of course!you are{name}!")
    elif "games" in msg:
        print("Chatbot:Guessing your interest is:",interest)
    elif "joke"in msg:
        print("Chatbot:",random.choice(["Why do programmers hate nature? because too many bugs!",
                                        "Why python is cool? because intendation matters!",
                                        "Debugging:Being the detective in a crime movie where you are the criminal"]))
    elif "help" in msg:
        print("Chatbot:Try asking me joke,my name,how are you,guess,help")
    else:
        print("Chatbot:",random.choice(["Tell me more!","That's interesting","Why do you think that?","Can you explain?"]))
