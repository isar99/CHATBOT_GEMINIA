from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

import os

load_dotenv()

llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY")
    )

template = PromptTemplate(
    template = "",
    input_variables = ["text"]
)

prompt = template.invoke({"text": "hello"})

result = llm.invoke(prompt)
print(result)
