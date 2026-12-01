
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI;
from langchain_core.prompts import ChatPromptTemplate;
from langchain_core.output_parsers import StrOutputParser;
load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("google_apikey");

llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite");

generic_prompt="You are a helpful assistant.provide the answer in english and also provide(translate) in {language} also."
prompt=ChatPromptTemplate.from_messages(
    [("system", generic_prompt),("user","{input}")]
)

parser=StrOutputParser();

chain=prompt | llm | parser;
response=chain.invoke({
    
    "language":"hindi",
    "input":"hello how are you",
})
print(response);