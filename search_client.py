"""Thin wrapper around the Tavily search API used by tracker.py."""

import os

import requests

TAVILY_API_URL = "https://api.tavily.com/search"
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")


def web_search(query: str, max_results: int = 5, timeout: int = 20) -> dict:
    """Run one web search and return a normalized result dict.

    Never raises on network/API errors — callers run these inside a
    ThreadPoolExecutor and a single failed search shouldn't kill the batch.
    """
    if not TAVILY_API_KEY:
        return {"query": query, "results": [], "error": "TAVILY_API_KEY not set"}

    try:
        resp = requests.post(
            TAVILY_API_URL,
            json={
                "api_key": TAVILY_API_KEY,
                "query": query,
                "search_depth": "advanced",
                "max_results": max_results,
                "include_answer": False,
            },
            timeout=timeout,
        )
        resp.raise_for_status()
        data = resp.json()
        results = [
            {
                "title": r.get("title", ""),
                "url": r.get("url", ""),
                "content": r.get("content", ""),
            }
            for r in data.get("results", [])
        ]
        return {"query": query, "results": results, "error": None}
    except Exception as exc:
        return {"query": query, "results": [], "error": str(exc)}
