from fastapi import FastAPI

app = FastAPI(title="WORN API")


@app.get("/")
def root():
    return {"message": "WORN API is running"}
