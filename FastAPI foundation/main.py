from fastapi import FastAPI 
from fastapi import Request
from dotenv import load_dotenv
import os
load_dotenv
import uvicorn
app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/debug/request-info")
async def request_info(request: Request):
    return {
        "method":request.method,
        "url":str(request.url),
        "headers":dict(request.headers),
        "query_params":dict(request.query_params)
    }

if __name__=="__main__":
    uvicorn.run("main:app", host=os.getenv("HOST"), port=os.getenv("PORT"), reload=True)