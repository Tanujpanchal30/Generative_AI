from openai import OpenAI
from dotenv import load_dotenv
import os 


load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY')
)

response = client.responses.create(
    model = "gpt-3.5-turbo",
    instructions = "Act as mu helpful assistant",
    input = "What is capital of gujarat ?"
)

print(response.output_text)