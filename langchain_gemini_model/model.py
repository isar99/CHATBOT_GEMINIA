from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

import os

load_dotenv()
llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY")
    )

def model_response(input_data="Hello GEMINI"):

    response = llm.invoke(input = input_data)
    content = response.content

    return content

print(model_response())
