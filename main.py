from llm_agent import agent

print("Retail AI Assistant Started")
print("Type exit to quit\n")

while True:
    query = input("User: ")

    if query.lower() == "exit":
        break

    response = agent.invoke(query)

    print("\nAssistant:")
    print(response["output"])
    print()