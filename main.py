from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner
from config.database import (GEMINI_API_KEY, connect_database, close_database,)
from instructions.student_instructions import STUDENT_AGENT_INSTRUCTIONS
from tools.student_tools import (create_student, find_students, update_student, delete_student)

gemini_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


student_agent = Agent(
    name = "Student Management Agent",
    instructions = STUDENT_AGENT_INSTRUCTIONS,
    model = OpenAIChatCompletionsModel(model="gemini-3.5-flash-lite",openai_client=gemini_client),
    tools = [create_student, find_students, update_student, delete_student],
)

def main():
    connect_database()

    print("Student Management Agent is ready!")
    print("Type 'exit' to stop.\n")

    while True:
        user_message = input("You: ").strip()

        if user_message.lower() == "exit":
            break

        if not user_message:
            continue

        result = Runner.run_sync(student_agent, user_message)
        print(f"Agent: {result.final_output}\n")

    close_database()


if __name__ == "__main__":
    main()