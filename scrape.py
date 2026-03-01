import asyncio
from playwright.async_api import async_playwright
import re

# URLs to scrape
URLS = [
    'https://sanand0.github.io/tdsdata/js_table/?seed=62',
    'https://sanand0.github.io/tdsdata/js_table/?seed=63',
    'https://sanand0.github.io/tdsdata/js_table/?seed=64',
    'https://sanand0.github.io/tdsdata/js_table/?seed=65',
    'https://sanand0.github.io/tdsdata/js_table/?seed=66',
    'https://sanand0.github.io/tdsdata/js_table/?seed=67',
    'https://sanand0.github.io/tdsdata/js_table/?seed=68',
    'https://sanand0.github.io/tdsdata/js_table/?seed=69',
    'https://sanand0.github.io/tdsdata/js_table/?seed=70',
    'https://sanand0.github.io/tdsdata/js_table/?seed=71'
]

async def scrape_table_sum(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url, wait_until="networkidle")
        await page.wait_for_selector("table")
        
        cells = await page.query_selector_all("table td, table th")
        total = 0
        count = 0
        
        for cell in cells:
            text = await cell.text_content()
            text = text.strip()
            if text and re.match(r'^-?\d+\.?\d*$', text):
                try:
                    num = float(text)
                    total += num
                    count += 1
                except:
                    pass
        
        await browser.close()
        print(f"  {url}: {total} ({count} numbers)")
        return total

async def main():
    print("=" * 60)
    print("PLAYWRIGHT TABLE SCRAPER")
    print("Email: 23f3001096@ds.study.iitm.ac.in")
    print("=" * 60)
    
    grand_total = 0
    for url in URLS:
        total = await scrape_table_sum(url)
        grand_total += total
    
    print("=" * 60)
    print(f"GRAND TOTAL: {grand_total}")
    print("=" * 60)
    
    with open("total.txt", "w") as f:
        f.write(str(grand_total))

if __name__ == "__main__":
    asyncio.run(main())