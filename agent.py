
# AI Study Assistant Agent

# Agent Memory
memory = []

# Tool 1: Calculator
def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return a / b

    else:
        return "Invalid operation"


# Tool 2: Study Assistant
def study_tool(topic):

    topics = {
        "python": "Python is a beginner-friendly programming language.",
        "ai": "Artificial Intelligence enables machines to perform intelligent tasks.",
        "rag": "RAG retrieves relevant information from documents before generating answers.",
        "agent": "An AI Agent understands tasks and uses tools to complete them."
    }

    return topics.get(
        topic.lower(),
        "Sorry, I don't have information about this topic."
    )


# Main Agent
print("===== AI STUDY ASSISTANT AGENT =====")
print("Commands:")
print("1. add 10 20")
print("2. subtract 20 5")
print("3. study python")
print("4. exit")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break

    memory.append(user_input)

    parts = user_input.lower().split()

    # Decide which tool to use
    if parts[0] in ["add", "subtract", "multiply", "divide"]:

        if len(parts) != 3:
            print("Agent: Please enter operation and two numbers.")
            continue

        try:
            a = float(parts[1])
            b = float(parts[2])

            result = calculator(a, b, parts[0])
            print("Agent:", result)

        except ValueError:
            print("Agent: Please enter valid numbers.")

    elif parts[0] == "study":

        if len(parts) < 2:
            print("Agent: Please enter a study topic.")
            continue

        topic = " ".join(parts[1:])
        result = study_tool(topic)
        print("Agent:", result)

    else:
        
        print("Agent: Unknown command. Please try again.")


