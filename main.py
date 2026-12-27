from llm import ask_llm

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    answer = ask_llm(question)

    print("Assistant:  ", answer)


