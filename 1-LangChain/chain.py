
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader;
from langchain_text_splitters import RecursiveCharacterTextSplitter;
from langchain_chroma import Chroma;
from langchain_community.embeddings import OllamaEmbeddings;
from langchain_core.prompts import ChatPromptTemplate;
from langchain_classic.chains.combine_documents import create_stuff_documents_chain;
from langchain_google_genai import ChatGoogleGenerativeAI;
from langchain_classic.chains import create_retrieval_chain;
load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("google_apikey")

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

text=TextLoader("./script.txt",encoding="utf-8").load();

text_splitter=RecursiveCharacterTextSplitter(chunk_size=300,chunk_overlap=50);
text_chunks=text_splitter.split_documents(text);

embeddings=OllamaEmbeddings(model="nomic-embed-text");

vectordb=Chroma.from_documents(documents=text_chunks,embedding=embeddings,persist_directory="./chroma_db_v2");

prompt=ChatPromptTemplate.from_template(
    
    """
    You are a helpful assistant. Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.
    <context>
    {context}
    </context>

Question:{input}

"""
)
query= "What port does staging run on?"
document_chain=create_stuff_documents_chain(llm=llm,prompt=prompt);
# response=document_chain.invoke({
#     "input":query,
#     "context":vectordb.as_retriever(search_kwargs={"k":2}).invoke(query)
# })
# print(response);
retriever=vectordb.as_retriever(search_kwargs={"k":2});
retrieval_chain=create_retrieval_chain(retriever=retriever,combine_docs_chain=document_chain);
response=retrieval_chain.invoke({"input":query});
print(response['answer']);
