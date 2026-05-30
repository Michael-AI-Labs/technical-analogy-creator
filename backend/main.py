from fastapi import FastAPI

from backend.routes.analogy_routes import router as analogy_router

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Technical Analogy Creator API"}


app.include_router(analogy_router)
