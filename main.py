import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import pandas as pd

app = FastAPI()
API_KEY = os.getenv("PY_RUNNER_API_KEY", "")

def auth(x_api_key: str | None):
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

@app.get("/health")
def health():
    return {"ok": True}

class SumJob(BaseModel):
    a: float
    b: float

@app.post("/sum")
def sum_numbers(job: SumJob, x_api_key: str | None = Header(default=None)):
    auth(x_api_key)
    return {"result": job.a + job.b}

class DescribeJob(BaseModel):
    rows: list[dict]

@app.post("/describe")
def describe(job: DescribeJob, x_api_key: str | None = Header(default=None)):
    auth(x_api_key)
    df = pd.DataFrame(job.rows)
    # Return basic profile info (safe + useful)
    return {
        "columns": df.columns.tolist(),
        "shape": [int(df.shape[0]), int(df.shape[1])],
        "describe": df.describe(include="all").fillna("").to_dict()
    }
