#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tech News Hot Topics Fetcher

Fetches trending tech topics from Tianapi (天行数据) sicprobe endpoint.
Saves hot_topics.json including original news fields: source, picUrl, ctime, raw_data.
"""

import json
import os
import sys
from datetime import datetime
from typing import List, Dict, Any

import requests

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')


def load_config() -> Dict[str, Any]:
    """Load configuration from config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")
    default_config = {
        "hot_search_api": "",
        "hot_search_api_key": "",
        "max_topics": 10,
        "output_dir": "./output"
    }

    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
            for key, value in default_config.items():
                if key not in config:
                    config[key] = value
            return config
    return default_config


def fetch_hot_topics(api_url: str, api_key: str = "") -> List[Dict[str, Any]]:
    """
    Fetch hot topics from the API.

    Args:
        api_url: The API endpoint URL
        api_key: Optional API key for the request

    Returns:
        List of hot topics with standardized format
    """
    if not api_url:
        raise ValueError("Hot search API URL not configured. Please set it in config.json")

    # Check if API key is needed (for Tianapi and similar)
    if "{apiKey}" in api_url or "tianapi" in api_url.lower():
        if not api_key:
            raise ValueError("API key not configured. Please set hot_search_api_key in config.json")
        # Build URL with API key
        if "{apiKey}" in api_url:
            api_url = api_url.replace("{apiKey}", api_key)
        else:
            # Add key as query parameter
            separator = "&" if "?" in api_url else "?"
            api_url = f"{api_url}{separator}key={api_key}"

    try:
        response = requests.get(api_url, timeout=30)
        response.raise_for_status()
        data = response.json()

        # Handle Tianapi specific format: {code: 200, msg: "success", result: {newslist: [...]}}
        if isinstance(data, dict):
            if "code" in data and data.get("code") == 200 and "result" in data:
                result = data["result"]
                if isinstance(result, dict):
                    # Tianapi sicprobe returns "newslist", others may use "list"
                    found = False
                    for list_key in ["newslist", "list"]:
                        if list_key in result and isinstance(result[list_key], list):
                            data = result[list_key]
                            found = True
                            break
                    if not found:
                        data = [result]
                elif isinstance(result, list):
                    data = result
                else:
                    data = [result]
            # Handle other common formats: {data: [...], list: [...], items: [...]}
            else:
                for key in ["data", "list", "items", "topics", "results", "newslist"]:
                    if key in data and isinstance(data[key], list):
                        data = data[key]
                        break
                else:
                    data = [data]

        if not isinstance(data, list):
            raise ValueError(f"Unexpected API response format: {type(data)}")

        config = load_config()

        # Normalize each topic
        normalized_topics = []
        for i, item in enumerate(data[:config["max_topics"]]):
            if not isinstance(item, dict):
                continue

            normalized = {
                "title": item.get("title") or item.get("name") or item.get("topic", ""),
                "rank": item.get("rank") or item.get("index") or i + 1,
                "heat": item.get("heat") or item.get("hot") or item.get("score") or 0,
                "url": item.get("url") or item.get("link") or "",
                "description": item.get("description") or item.get("summary") or "",
                "category": item.get("category") or "tech",
                "source": item.get("source") or "",
                "picUrl": item.get("picUrl") or "",
                "ctime": item.get("ctime") or "",
                "fetched_at": datetime.now().isoformat(),
                "raw_data": item
            }

            if normalized["title"]:
                normalized_topics.append(normalized)

        return normalized_topics

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Failed to fetch from API: {e}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON response: {e}")


def save_topics(topics: List[Dict[str, Any]], output_path: str) -> None:
    """Save topics to JSON file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({
            "fetched_at": datetime.now().isoformat(),
            "count": len(topics),
            "topics": topics
        }, f, ensure_ascii=False, indent=2)


def main():
    """Main entry point."""
    print("Fetching tech news hot topics...")

    config = load_config()

    if not config["hot_search_api"]:
        print("Error: hot_search_api not configured in config.json")
        print("Please edit config.json and add your API URL.")
        sys.exit(1)

    try:
        topics = fetch_hot_topics(config["hot_search_api"], config.get("hot_search_api_key", ""))
        print(f"Successfully fetched {len(topics)} topics")

        # Save to output directory
        output_dir = config["output_dir"]
        if not os.path.isabs(output_dir):
            output_dir = os.path.join(os.path.dirname(__file__), "..", output_dir)

        output_path = os.path.join(output_dir, "hot_topics.json")
        save_topics(topics, output_path)
        print(f"Saved to: {output_path}")

        # Display preview
        print("\nHot Topics Preview:")
        print("-" * 60)
        for topic in topics[:5]:
            ctime = f" [{topic['ctime']}]" if topic.get('ctime') else ""
            print(f"  #{topic['rank']} {topic['title']}{ctime}")
        if len(topics) > 5:
            print(f"  ... and {len(topics) - 5} more")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
