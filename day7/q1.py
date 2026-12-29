
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_model_call
import os

# Student database
students = {
    101: {"name": "Gayatri", "marks": [80, 75, 90]},
    102: {"name": "Ashwin", "marks": [60, 70, 65]},
    103: {"name": "Sweety", "marks": [30, 25, 40]}
}

@tool
def search_student(roll_no: int) -> str:
    """Search student details using roll number."""
    if roll_no in students:
        return str(students[roll_no])
    return "Student not found"

@tool
def check_marks(roll_no: int) -> str:
    """Get marks of a student using roll number."""
    if roll_no in students:
        return str(students[roll_no]["marks"])
    return "Student not found"

@tool
def calculate_percentage(roll_no: int) -> float:
    """Calculate student percentage using marks."""
    if roll_no in students:
        marks = students[roll_no]["marks"]
        percentage = sum(marks) / len(marks)
        return percentage
    return -1

@tool
def check_result(roll_no: int) -> str:
    """Check whether student is Pass or Fail. Passing marks are 35 in each subject."""
    if roll_no in students:
        marks = students[roll_no]["marks"]
        if all(mark >= 35 for mark in marks):
            return "PASS"
        return "FAIL"
    return "Student not found"

# Logging middleware
@wrap_model_call
def logging_middleware(request, handler):
    print("Calling LLM...")
    response = handler(request)
    print("LLM execution completed.")
    return response

# Initialize LLM
llm = init_chat_model(
    "groq:openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.0
)

tools = [
    search_student,
    check_marks,
    calculate_percentage,
    check_result
]

agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[logging_middleware],
    system_prompt="""
    You are a Student Assistant.
    Help students with their details, marks, percentage and result.
    Use available tools whenever required.
    Answer in short and simple language.
    """
)

# Conversation history
conversation = []

while True:
    question = input("\nAsk anything: ")

    if question == "exit":
        break

    conversation.append({
        "role": "user",
        "content": question
    })

    result = agent.invoke({
        "messages": conversation
    })

    # Display message history
    for msg in result["messages"]:
        print(msg)

    answer = result["messages"][-1]
    print("\nAnswer:", answer.content)

    conversation = result["messages"]
