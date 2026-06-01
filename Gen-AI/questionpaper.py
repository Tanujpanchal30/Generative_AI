from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
import os
from fastapi import FastAPI
from pydantic import BaseModel


load_dotenv()

app = FastAPI()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant.give output in Json format"),
        ("user","Create a question paper on topic {topic} of total marks {totalMarks} {questionType} type questions and marks per question is {marksPerQuestion}")
    ]
)

parser = PydanticOutputParser()

chain = prompt | client | parser 

Question = []

class Questionpaper(BaseModel):
    topic: str
    totalMarks: int
    questionType: str
    marksPerQuestion: int


@app.post("/questionpaperGenerator/")
def que_paper(question: Questionpaper):


    response = chain.invoke(
        {
            "topic": question.topic,
            "totalMarks": question.totalMarks,
            "questionType": question.questionType,
            "marksPerQuestion": question.marksPerQuestion 
        }
    )

    Question.append(response)

    return {
        "msg": "Question paper generated successfully",
        "question_paper": response
    }

