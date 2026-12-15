from fastapi import FastAPI;
from fastapi import Request
from dotenv import load_dotenv
import uvicorn
import os
load_dotenv()

app=FastAPI();

@app.get('/')
def check_point():
    return {"status":"healthy"}


if __name__=="__main__":
    uvicorn.run("main:app",host=os.getnev("host"),port=os.getenv("port"),reload=True)