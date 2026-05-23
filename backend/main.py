from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Technical Analogy Creator API"}
