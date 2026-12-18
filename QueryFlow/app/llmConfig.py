

from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import TriageSchema

def get_google_genai_model(api_key: str, model_name: str) -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(api_key=api_key, model=model_name)


def generate_response(model: ChatGoogleGenerativeAI, prompt: str) -> str:


    structured_output = model.with_structured_output(TriageSchema)

    response = structured_output.invoke(prompt)

    return response