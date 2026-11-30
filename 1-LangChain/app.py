
from langchain_community.document_loaders import TextLoader;
from langchain_community.document_loaders import PyPDFLoader;
loader= TextLoader("./script.txt",encoding="utf-8");
text=loader.load();
print(text);
print(text[0].page_content);

pdfloader= PyPDFLoader("./sample.pdf");
pdftext=pdfloader.load();
print(pdftext);