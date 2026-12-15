import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

def get_jobs(city: str = ""):
    conn = sqlite3.connect("data/jobs.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    if city:
        cur.execute("SELECT * FROM jobs WHERE 城市 = ?", (city,))
    else:
        cur.execute("SELECT * FROM jobs")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

@app.get("/")
def read_root():
    return {"message": "招聘数据助手", "status": "ok"}

@app.get("/hello/{name}")
def hello(name: str):
    return {"hello": name}

# ---------- 第 1 站：路径参数 ----------
@app.get("/jobs/{job_id}")
def get_job(job_id: int):
    return {
        "job_id": job_id,
        "类型": type(job_id).__name__,
    }

# ---------- 第 2 站：查询参数 ----------
@app.get("/jobs")
def list_jobs(city: str = "", min_salary: int = 0):
    jobs = get_jobs(city)
    return {"count": len(jobs), "jobs": jobs}

# ---------- 第 3 站：Pydantic + POST ----------
class JobCreate(BaseModel):
    title: str
    city: str
    salary: int
    experience: str = "不限"


@app.post("/jobs")
def create_job(job: JobCreate):
    return {
        "收到": job,
        "标题": job.title,
        "薪资": job.salary,
    }