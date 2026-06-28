print("============ Welcome this is Maya, your mini AI chat bot ============")
user_name = str((input("Maya: Hi! i'm Maya. What should i call you?:" )))
print(f"Maya: Nice to meet you, {user_name}!!")
while True:
    user_input = input("You: ")
    if user_input == "exit":
        print("Maya: Goodbye! Have a great day!")
        break
    elif user_input == "bye":
        print("Maya: Goodbye! Have a great day!")
        break  
    
    
    maya_respones = {
        "hello" : f"Maya: Hello {user_name}!, i'm Maya. Nice to meet you!!",
        "hi" : f"Maya: Hi {user_name}!, i'm Maya!!",
        "maya" : f"Maya: Hello {user_name}!, maya here!!",
        "what's your name?" : "Maya: My name is Maya!",
        "who are you?" : "Maya: I'm Maya, your mini AI Assistant!",
        "who created you?" : "Maya: I was created by raffa!",
        "how are you?" : "Maya: I'm doing great! Thanks for asking.",
        "what can you do?" : "Maya: I can answer simple questions and chat with you.",
        "tell me a joke" : "Maya: Why do programmers prefer dark mode?, Because light attracts bugs!",
        "what's your favorite programming language?" : "Maya: I don't have personal preferences, but python is the one of the most popular.",
        "do you sleep?" : "Maya: Nope! i'm always ready to help whenever you need me."
    }
    lower_text = user_input.lower()
    if lower_text in maya_respones:
        print(maya_respones[lower_text])
    else:
        print("Maya: Sorry, i don't know how to answer that yet.")