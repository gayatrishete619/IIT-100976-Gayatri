
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_model_call
import os

accounts = {
    101: {
        "name": "Rahul",
        "balance": 5000,
        "transactions": []
    },
    102: {
        "name": "Priya",
        "balance": 8000,
        "transactions": []
    }
}

@tool
def check_balance(account_no: int) -> str:
    """Check account balance using account number."""
    if account_no in accounts:
        return str(accounts[account_no]["balance"])
    return "Account not found"

@tool
def deposit_money(account_no: int, amount: float) -> str:
    """Deposit money into an account."""
    if account_no not in accounts:
        return "Account not found"

    if amount <= 0:
        return "Invalid deposit amount"

    accounts[account_no]["balance"] += amount
    accounts[account_no]["transactions"].append(
        f"Deposited Rs.{amount}"
    )

    return "Money deposited successfully"

@tool
def withdraw_money(account_no: int, amount: float) -> str:
    """Withdraw money from an account."""
    if account_no not in accounts:
        return "Account not found"

    if amount <= 0:
        return "Invalid withdrawal amount"

    if accounts[account_no]["balance"] >= amount:
        accounts[account_no]["balance"] -= amount
        accounts[account_no]["transactions"].append(
            f"Withdrawn Rs.{amount}"
        )
        return "Money withdrawn successfully"

    return "Insufficient balance"

@tool
def transaction_history(account_no: int) -> str:
    """Display recent transactions of an account."""
    if account_no in accounts:
        return str(accounts[account_no]["transactions"])
    return "Account not found"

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
    check_balance,
    deposit_money,
    withdraw_money,
    transaction_history
]

agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[logging_middleware],
    system_prompt="""
    You are a Banking Assistant.
    Help users check balance, deposit money,
    withdraw money and view transaction history.
    Always use tools to perform banking operations.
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
