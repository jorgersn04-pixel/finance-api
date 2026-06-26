from fastapi import FastAPI

app = FastAPI(title="Finance API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Finance API funcionando!"}