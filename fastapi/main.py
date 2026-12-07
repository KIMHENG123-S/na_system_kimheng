from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "kimheng e20221484"}



