
from langchain_community.document_loaders import TextLoader;
from langchain_community.document_loaders import PyPDFLoader;
from langchain_text_splitters import RecursiveCharacterTextSplitter;
# loader= TextLoader("./script.txt",encoding="utf-8");
# text=loader.load();
# print(text);
# print(text[0].page_content);

pdfloader= PyPDFLoader("./sample.pdf");
pdftext=pdfloader.load();
# print(pdftext);

text_splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100);
text_chunks=text_splitter.split_documents(pdftext);
# print(text_chunks);
print(text_chunks[0].page_content);

speech=""
with open("script.txt") as f:
        speech=f.read();

text_split=RecursiveCharacterTextSplitter(chunk_size=50,chunk_overlap=20);
text=text_split.create_documents([speech]);
print(text);