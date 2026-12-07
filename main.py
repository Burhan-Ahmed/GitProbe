from fastapi import FastAPI

app = FastAPI(title="Home")


@app.get("/")
def home():
    return "This is home Page"
