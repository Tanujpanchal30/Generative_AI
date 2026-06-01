from fastapi import FastAPI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel
import os

load_dotenv()

app = FastAPI()

project = []

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a project documentation generator,{format}"),
        ("user","Create a project documentation of {defination} defination using {tech} technologies with features {feature} and include definition, objectives, workflow, architecture, modules, and conclusion")
    ]
)


class ProjectDetails(BaseModel):
    project_name: str
    technologies: list[str]
    features: list[str]


class Module(BaseModel):
    module_name: str
    module_description: str


class DocumentationStructure(BaseModel):
    project_name: str
    definition: str
    objectives: list[str]
    technologies_used: list[str]
    features: list[str]
    workflow: str
    architecture: str
    modules: list[Module]
    conclusion: str




@app.post("/project-documentation/")
def generate_documentation(project_data: ProjectDetails):

    parser = PydanticOutputParser(
        pydantic_object=DocumentationStructure
    )

    chain = prompt | client | parser

    response = chain.invoke(
        {
            "project_name": project_data.project_name,
            "technologies": ", ".join(project_data.technologies),
            "features": ", ".join(project_data.features),
            "format_instructions": parser.get_format_instructions()
        }
    )

    project.append(response)

    return {
        "message": "Project documentation generated successfully",
        "documentation": response
    }