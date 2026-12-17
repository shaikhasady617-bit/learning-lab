import os
from dotenv import load_dotenv  
from pydantic import BaseModel, Field

load_dotenv()


class AppConfig(BaseModel):
    database_url:str=Field(default_factory=lambda: os.environ["DATABASE_URL"]);
    api_key:str=Field(default_factory=lambda: os.environ["API_KEY"]);
    model_name:str=Field(default_factory=lambda: os.environ["Model_name"]);
    temperature:float=Field(default=0.0,ge=0.0,le=2.0);


class TokenUsage(BaseModel):
    model:str
    prompt:str
    input_tokens:int=0
    output_tokens:int=0
    total_tokens:int=0
    response:str

