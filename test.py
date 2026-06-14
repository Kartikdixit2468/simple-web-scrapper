import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://www.scaler.com/school-of-technology",
            deep_crawl=True,
            max_depth=3,          # How many levels deep
            max_pages=500,        # Stop after 500 pages
        )

        print(result)

asyncio.run(main())