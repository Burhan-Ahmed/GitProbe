from fastapi import FastAPI

app = FastAPI(description="Working on FastAPI")


@app.get("/")
def home():
    return "This is home Page"
