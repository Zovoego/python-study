from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "招聘数据助手", "status": "ok"}

@app.get("/hello/{name}")
def hello(name: str):
    return {"hello": name}