from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Morning"}

@app.get("/hello")
def read_api_hello():
    return {"message": "Hello "}

@app.get("/api")
def read_api_hello():
    return {"message": "API"}

