from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain.agents import create_agent 

load_dotenv()

llm = ChatNVIDIA(
    model="nvidia/nemotron-3.5-lightning-30b-a3b"
)

def getPrompt():
    user_prompt = input("You: ")
    return user_prompt

nvidia_model = ChatNVIDIA(
    model = "nvidia/nemotron-3.5-super-vl-120b-a12b",
)

agent = create_agent(
    model = nvidia_model,
    tools=[],
    system_prompt = """You are an chatbot AI agent that gives creative response to the user's prompt"""
)

response = agent.invoke(
    {"message" : [getPrompt()],}
)

print(response["messages"][-1].content)