try:
    from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError
    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False

from urllib.parse import urlparse
from typing import List, Dict


class ScrapingError(Exception):
    pass


def validate_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


async def scrape_website(url: str, selector: str, timeout: int = 30000) -> Dict:
    if not PLAYWRIGHT_AVAILABLE:
        raise ScrapingError("Playwright is not installed. Run: python -m pip install playwright && python -m playwright install chromium")

    if not validate_url(url):
        raise ScrapingError("Invalid URL provided")

    if not selector or not selector.strip():
        raise ScrapingError("Selector cannot be empty")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        try:
            await page.goto(url, timeout=timeout, wait_until="domcontentloaded")
            elements = await page.query_selector_all(selector)

            if not elements:
                return {
                    "url": url,
                    "selector": selector,
                    "elements": [],
                    "count": 0,
                    "message": "No elements found matching the selector"
                }

            extracted_data = []
            for element in elements:
                text = await element.inner_text()
                extracted_data.append(text.strip() if text else "")

            await browser.close()

            return {
                "url": url,
                "selector": selector,
                "elements": extracted_data,
                "count": len(extracted_data)
            }

        except PlaywrightTimeoutError:
            await browser.close()
            raise ScrapingError(f"Timeout while loading {url}")
        except Exception as e:
            await browser.close()
            raise ScrapingError(f"Error scraping website: {str(e)}")
