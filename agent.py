import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, ToolMessage

from pprint import pprint

from tools import check_room_availability_tool

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found!")

# Initialize Gemini
llm = ChatGoogleGenerativeAI(model = "gemini-3.5-flash-lite", api_key=api_key)

# Give Gemini access to our tool
llm_with_tools = llm.bind_tools([check_room_availability_tool])

# Ask Gemini a question
print("\nAssistant: What would you like to know about room availability?")
question = input("\nYou: ")

response = llm_with_tools.invoke([
    HumanMessage(content=question)
])

# Execute the tool
tool_call = response.tool_calls[0]

tool_result = check_room_availability_tool.invoke(
    tool_call["args"]
)

# Send the result back to Gemini
final_response = llm_with_tools.invoke([
    HumanMessage(content=question),
    response,
    ToolMessage(
        content=str(tool_result),
        tool_call_id=tool_call["id"]
    )
])

# pprint(final_response.content, indent=4)
print("\nAssistant: ")

for block in final_response.content:
    if block.get("type") == "text":
        print(block["text"])