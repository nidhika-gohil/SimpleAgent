from app.agents.starter_agent import app
from langchain_core.messages import HumanMessage

def chat():
  print("🤖 Agent ready (type 'exit' to quit)\n")

  state = {"messages": []}

  while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
      break

    state["messages"].append(HumanMessage(content=user_input))

    state = app.invoke(state)

    print("Agent:", state["messages"][-1].content)


if __name__ == "__main__":
  chat()