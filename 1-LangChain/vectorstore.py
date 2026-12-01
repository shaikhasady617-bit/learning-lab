
from langchain_chroma import Chroma;
from langchain_text_splitters import RecursiveCharacterTextSplitter;
from langchain_community.embeddings import OllamaEmbeddings;
from langchain_community.document_loaders import TextLoader;

loader=TextLoader("./script.txt",encoding="utf-8");
text=loader.load();

text_splitter=RecursiveCharacterTextSplitter(chunk_size=50,chunk_overlap=20);
text_chunks=text_splitter.split_documents(text);

embeddings = OllamaEmbeddings(model="nomic-embed-text");

vectordb= Chroma.from_documents(documents=text_chunks,embedding=embeddings,persist_directory="./chroma_db");
query="What port does staging run on?"
# answer=vectordb.similarity_search(query);
# print(answer[0].page_content);

db2=Chroma(persist_directory="./chroma_db",embedding_function=embeddings);
# docs=db2.similarity_search(query);
# print(docs[0].page_content);

retriever=db2.as_retriever(search_kwargs={"k":2}) 
docs=retriever.invoke(query)
print(docs[0].page_content);