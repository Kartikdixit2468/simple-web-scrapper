import asyncio
import sys

# Must be at the very top before any other imports
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

from flask import Flask, request, jsonify
from crawl4ai import AsyncWebCrawler

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})

@app.route("/crawl", methods=["POST"])
def crawl():
    data = request.get_json()
    
    if not data or "url" not in data:
        return jsonify({"error": "url is required"}), 400
    
    url = data["url"]
    
    async def run_crawler():
        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(
                url=url,
                deep_crawl=True,
                max_depth=3,
                max_pages=500,
            )
        return str(result)
    
    try:
        result = asyncio.run(run_crawler())
        return jsonify({"url": url, "result": result})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/crawl-test", methods=["GET"])
def crawl_test():
    url = "https://www.scaler.com/school-of-technology"  # Default URL if not provided
    
    async def run_crawler():
        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(
                url=url,
                # deep_crawl=True,
                # max_depth=2,
                # max_pages=10,
            )
        return str(result)
    
    try:
        result = asyncio.run(run_crawler())
        return jsonify({"url": url, "result": result})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=8000, host="0.0.0.0")

