#!/usr/bin/env python3
"""
Test script for web browsing and scraping capabilities using curl-like functionality
"""

import asyncio
import sys
import os
import json
import requests

# Add the codeagent directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'codeagent'))

async def test_web_browsing_curl():
    """Test web browsing capabilities using direct function calls"""

    print("Testing web browsing capabilities...")

    # Test 1: Browse google.com
    print("\n1. Testing google.com browsing...")
    try:
        from api.routes.web_routes import browse_url
        result = await browse_url("https://google.com", include_content=True)
        print(f"✅ Browse URL success: {result['status']}")
        print(f"   URL: {result['url']}")
        print(f"   Title: {result.get('title', 'N/A')}")
        print(f"   Content length: {len(result.get('content', ''))}")
        print(f"   Response time: {result.get('response_time', 0):.2f}s")
    except Exception as e:
        print(f"❌ Browse URL failed: {e}")

    # Test 2: Browse amazon.com
    print("\n2. Testing amazon.com browsing...")
    try:
        result = await browse_url("https://amazon.com", include_content=True)
        print(f"✅ External browse success: {result['status']}")
        print(f"   URL: {result['url']}")
        print(f"   Title: {result.get('title', 'N/A')}")
        print(f"   Content length: {len(result.get('content', ''))}")
    except Exception as e:
        print(f"❌ External browse failed: {e}")

    # Test 3: Test web scraping with selectors
    print("\n3. Testing web scraping with selectors...")
    try:
        from src.api.routes.web_routes import scrape_web_content
        selectors = {
            'title': 'h1',
            'headings': 'h1,h2,h3',
            'paragraphs': 'p',
            'links': 'a'
        }
        result = await scrape_web_content("https://google.com", selectors, True, False, 1)
        print(f"✅ Scrape with selectors success: {result['status']}")
        print(f"   URL: {result['url']}")
        extracted = result.get('extracted_content', {})
        print(f"   Extracted keys: {list(extracted.keys())}")
        if 'title' in extracted:
            print(f"   Title content: {extracted['title'][:100]}...")
    except Exception as e:
        print(f"❌ Scrape with selectors failed: {e}")

    # Test 4: Test web search
    print("\n4. Testing web search functionality...")
    try:
        from src.api.routes.web_routes import search_web
        result = await search_web("python programming tutorial", "google", 3, False)
        print(f"✅ Web search success: {result['status']}")
        print(f"   Query: {result['query']}")
        print(f"   Engine: {result['engine']}")
        print(f"   Total results: {result.get('total_results', 0)}")
        results = result.get('results', [])
        if results:
            print(f"   First result title: {results[0].get('title', 'N/A')[:50]}...")
    except Exception as e:
        print(f"❌ Web search failed: {e}")

    print("\nWeb browsing and scraping tests completed!")

def test_curl_simulation():
    """Simulate curl requests to test the API endpoints"""
    print("\nSimulating curl requests...")

    # Test health endpoint
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        print(f"✅ Health check: {response.status_code}")
        print(f"   Response: {response.json()['status']}")
    except Exception as e:
        print(f"❌ Health check failed: {e}")

    # Test API root
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        print(f"✅ API root: {response.status_code}")
        print(f"   Content-Type: {response.headers.get('content-type', 'N/A')}")
    except Exception as e:
        print(f"❌ API root failed: {e}")

if __name__ == "__main__":
    print("Starting comprehensive web browsing and scraping tests...")
    asyncio.run(test_web_browsing_curl())
    test_curl_simulation()
    print("\nAll tests completed!")