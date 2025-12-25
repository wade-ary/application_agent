"""
Web scraping module to extract text from job posting web pages.
"""

import requests
from bs4 import BeautifulSoup
from typing import Optional




from playwright.sync_api import sync_playwright

def scrape_job_posting(url: str) -> str | None:
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            )
            page.goto(url, timeout=30000)
            page.wait_for_load_state("networkidle")

            text = page.inner_text("body")
            browser.close()
            return text

    except Exception as e:
        print("Scraping failed:", e)
        return None

if __name__ == "__main__":
    # Example usage
    test_url = "https://velera.wd5.myworkdayjobs.com/VeleraCareers/job/Remote-USA/Intern---ServiceNow-Engineer--REMOTE-_8898?utm_source=Simplify&ref=Simplify"
    if test_url:
        result = scrape_job_posting(test_url)
        if result:
            print("\n" + "="*80)
            print("SCRAPED TEXT:")
            print("="*80)
            print(result)
        else:
            print("Failed to scrape the web page.")
