from typing import Literal
from pydantic import BaseModel,Field;
from dotenv import load_dotenv
import os
load_dotenv()

class AppConfig(BaseModel):
    api_key:str=Field(default_factory=lambda: os.environ["api_key"])
    model_name:str=Field(default_factory=lambda: os.environ["model_name"])
    port:int=Field(default_factory=lambda: int(os.environ["port"]))


class TriageSchema(BaseModel):
    intent:Literal["question", "complaint", "praise"] = Field(..., description="The intent of the user input")
    urgency:Literal["low", "medium", "high"] = Field(..., description="The urgency of the user input")
    entity:Literal["product", "service", "other"] = Field(..., description="The entity of the user input")
    rewritten_query:str = Field(..., description="The rewritten query based on the user input")

