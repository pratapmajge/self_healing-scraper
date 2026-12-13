from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from scraper import scrape_website, ScrapingError

app = FastAPI(title="Self-Healing Scraper API")


class ScrapeRequest(BaseModel):
    url: str
    selector: str
    timeout: int = 30000


@app.get("/")
def read_root():
    return {"message": "Self-Healing Scraper API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/v1/scrape")
async def scrape_endpoint(request: ScrapeRequest):
    try:
        result = await scrape_website(request.url, request.selector, request.timeout)
        return result
    except ScrapingError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
