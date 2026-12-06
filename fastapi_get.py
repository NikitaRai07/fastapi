# Import FastAPI, create your app, decorate a function with @app.get("/path"), and return a dictionary.

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message":"hello, world"}
# http://127.0.0.1:8000
# http://127.0.0.1:8000/docs

#  python -m uvicorn fastapi_get:app --reload 