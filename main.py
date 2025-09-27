from fastapi import FastAPI

app = FastAPI()

def greet():
    return "hello"

say_hello = greet

@app.get("/")
def root():
    return {"message":say_hello()}