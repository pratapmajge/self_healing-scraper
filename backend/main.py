from fastapi import FastAPI

app = FastAPI(title="Self-Healing Scraper API")


@app.get("/")
def read_root():
    return {"message": "Self-Healing Scraper API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
