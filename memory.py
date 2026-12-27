# Agent Memory

memory = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break

    memory.append(user_input)

    print("Agent: I received your message.")

    print("Conversation Memory:", memory)