from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

from app.config import AppConfig
from app.llmConfig import get_google_genai_model, generate_response

config = AppConfig()
model = get_google_genai_model(config.api_key, config.model_name)

app = FastAPI()


class QueryRequest(BaseModel):
    prompt: str


@app.get("/")
def root():
    return {"message": "Hello World"}


@app.post("/query")
def query(payload: QueryRequest):
    answer = generate_response(model, payload.prompt)
    return {"response": answer}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=int(config.port),
        reload=False,
    )
