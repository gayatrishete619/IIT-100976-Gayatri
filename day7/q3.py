
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_model_call
import os

books = {
    1: {
        "title": "Python Programming",
        "available": True,
        "issued_to": None
    },
    2: {
        "title": "Java Programming",
        "available": True,
        "issued_to": None
    },
    3: {
        "title": "Data Structures",
        "available": False,
        "issued_to": 101
    }
}

@tool
def search_book(title: str) -> str:
    """Search books by title."""
    for book_id, book in books.items():
        if title.lower() in book["title"].lower():
            return str(book)
    return "Book not found"

@tool
def check_availability(title: str) -> str:
    """Check availability of a book by title."""
    for book in books.values():
        if title.lower() in book["title"].lower():
            if book["available"]:
                return "Book is available"
            return "Book is not available"
    return "Book not found"

@tool
def issue_book(title: str, student_id: int) -> str:
    """Issue an available book to a student."""
    for book in books.values():
        if title.lower() in book["title"].lower():

            if book["available"]:
                book["available"] = False
                book["issued_to"] = student_id
                return "Book issued successfully"

            return "Book is already issued"

    return "Book not found"

@tool
def return_book(title: str, student_id: int) -> str:
    """Return a book issued to a student."""
    for book in books.values():
        if title.lower() in book["title"].lower():

            if not book["available"] and book["issued_to"] == student_id:
                book["available"] = True
                book["issued_to"] = None
                return "Book returned successfully"

            return "Book is not issued to this student"

    return "Book not found"

@wrap_model_call
def logging_middleware(request, handler):
    print("Calling LLM...")
    response = handler(request)
    print("LLM execution completed.")
    return response

llm = init_chat_model(
    "groq:openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.0
)

tools = [
    search_book,
    check_availability,
    issue_book,
    return_book
]

agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[logging_middleware],
    system_prompt="""
    You are a Library Assistant.
    Help users search, check availability,
    issue and return books.
    Always use available tools to perform operations.
    Answer in short and simple language.
    """
)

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

    for msg in result["messages"]:
        print(msg)

    answer = result["messages"][-1]
    print("\nAnswer:", answer.content)

    conversation = result["messages"]
