qa_data = {
    "hi": "Hello! How can I help you today?",
    "how are you": "I'm just code, but thanks for asking!",
    "what is your name": "I'm a simple Python chatbot."
}

user_name = None 
while True:
    user_input = input("You: ")

    if user_input in ["exit", "quit", "bye"]:
        print("Bot: Goodbye!")
        break

    if "my name is" in user_input:
        user_name = user_input.replace("my name is", "")
        print(f"Bot: Nice to meet you, {user_name}!")
        continue

    if user_name is None:
        print("Bot: I don't know your name yet. Please tell me by saying 'my name is ...'")
        continue

    if "add" in user_input:
        try:
            parts = user_input.replace("add", "")
            numbers = [int(num) for num in parts if num.isdigit()]
            result = sum(numbers)
            print(f"Bot: The sum is {result}")
        except:
            print("Bot: Please provide numbers after 'add'.")
        continue

    if "subtract" in user_input:
        try:
            parts = user_input.replace("subtract", "")
            numbers = [int(num) for num in parts if num.isdigit()]
            if len(numbers) >= 2:
                result = numbers[0] - numbers[1]
                print(f"Bot: The result is {result}")
            else:
                print("Bot: Please provide two numbers after 'subtract'.")
        except:
            print("Bot: Please provide numbers after 'subtract'.")
        continue

    if user_input in qa_data:
        print("Bot:", qa_data[user_input])
    else:
        print("Bot: Sorry, I don’t know about that.")