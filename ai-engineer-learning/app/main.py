from fastapi import FastAPI

app = FastAPI()

@app.get("/convert")

def amount(amount : float):
    return { "USD" : amount / 86}