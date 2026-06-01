from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os 

load_dotenv()

client =  ChatOpenAI(
    model = "gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("user", "create a question paper on topic {topic}, of marks {marks} and {difficulty} difficulty")
    ]

)

user_topic = input("Enter Subject Name:")
user_marks = input("Enter Paper Marks:")
user_difficulty=input("Enter Paper Difficulty Level:")

chain = prompt | client
response = chain.stream(
    {
        "topic" : user_topic,
        "marks" : user_marks,
        "difficulty" : user_difficulty
    }
)
for chunk in response:
    print(chunk.content, end="")