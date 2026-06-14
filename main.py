from fastapi import FastAPI, Header
from app.auth.jwt_handler import decode_token
from app.services.rag_pipeline import run_rag

app = FastAPI()

@app.post("/query")
def query_rag(query: str, authorization: str = Header(...)):
    token = authorization.split(" ")[1]
    user = decode_token(token)
    role = user["role"]
    return run_rag(query, role)
