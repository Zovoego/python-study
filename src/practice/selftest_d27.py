from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 第 1 题：GET 路径参数
# 实现 GET /hello/{name}，返回 {"hello": name}
@app.get("/hello/{name}")
def hello(name: str):
    return {"hello": name}
# 第 2 题：GET 查询参数
# 实现 GET /jobs?city=北京，返回 {"city": city}
@app.get("/jobs")
def list_jobs(city: str = ""):
    return {"city": city}

# 第 3 题：Pydantic + POST
# 定义 JobCreate(title, city, salary)，实现 POST /jobs 接收它并原样返回
class JobCreate(BaseModel):
    title: str
    city: str
    salary: int

@app.post("/jobs")
def create_job(job: JobCreate):
    return job