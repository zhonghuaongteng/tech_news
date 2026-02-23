#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tech News Topic Analyzer - Claude Code Mode

This script prepares analysis tasks for Claude Code and loads the results back.

Usage:
  python analyze_topics.py --analyze-with-claude
      Creates output/pending_analysis.json for Claude to fill in.

  python analyze_topics.py --load-pending
      Loads Claude's completed analysis from pending_analysis.json
      and saves to analyzed_topics.json.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from typing import List, Dict, Any

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')


def load_config() -> Dict[str, Any]:
    """Load configuration from config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")
    default_config = {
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


def load_hot_topics(input_path: str) -> List[Dict[str, Any]]:
    """Load hot topics from JSON file."""
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data.get("topics", [])


def create_pending_analysis(topics: List[Dict[str, Any]], output_path: str) -> None:
    """
    Create a pending_analysis.json file with task items for Claude to analyze.

    Each topic has a placeholder analysis dict that Claude should fill in.
    """
    pending = []
    for topic in topics:
        pending.append({
            "topic": {
                "title": topic["title"],
                "rank": topic.get("rank", 0),
                "heat": topic.get("heat", 0),
                "url": topic.get("url", ""),
                "description": topic.get("description", ""),
                "source": topic.get("source", ""),
                "picUrl": topic.get("picUrl", ""),
                "ctime": topic.get("ctime", ""),
            },
            # Claude should fill in this analysis object
            "analysis": {
                "name": "",
                "core_breakthrough": "",
                "implementing_unit": "",
                "region": "",
                "interesting_score": 0,
                "frontier_score": 0,
                "impact_score": 0,
                "total_score": 0,
                "analysis": "",
                "tech_trivia": "",
                "application_directions": "",
                "shanghai_connection": "",
                "tech_tags": [],
                "related_links": []
            }
        })

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({
            "created_at": datetime.now().isoformat(),
            "count": len(pending),
            "instruction": (
                "Claude: Please fill in the 'analysis' object for each item. "
                "Scoring: interesting_score<=10, frontier_score<=50, impact_score<=40, "
                "total_score = sum of the three. Analyze in Chinese."
            ),
            "items": pending
        }, f, ensure_ascii=False, indent=2)

    print(f"Created pending analysis file: {output_path}")
    print(f"Topics to analyze: {len(pending)}")
    print("\nPlease ask Claude to analyze these topics by reading the file.")
    print("Claude should fill in the 'analysis' object for each item, then run:")
    print("  python scripts/analyze_topics.py --load-pending")


def load_pending_analysis(pending_path: str, output_path: str) -> None:
    """
    Load completed analysis from pending_analysis.json and save to analyzed_topics.json.
    """
    if not os.path.exists(pending_path):
        print(f"Error: {pending_path} not found.")
        print("Run with --analyze-with-claude first, then have Claude fill in the analysis.")
        sys.exit(1)

    with open(pending_path, "r", encoding="utf-8") as f:
        pending = json.load(f)

    items = pending.get("items", [])
    analyzed = []

    for item in items:
        topic = item.get("topic", {})
        analysis = item.get("analysis", {})

        # Merge topic original fields into analysis
        analysis["original_title"] = topic.get("title", "")
        analysis["original_rank"] = topic.get("rank", 0)
        analysis["original_heat"] = topic.get("heat", 0)
        analysis["original_url"] = topic.get("url", "")
        analysis["original_description"] = topic.get("description", "")
        analysis["original_source"] = topic.get("source", "")
        analysis["original_picUrl"] = topic.get("picUrl", "")
        analysis["original_ctime"] = topic.get("ctime", "")
        analysis["analyzed_at"] = datetime.now().isoformat()

        # Use title as name fallback
        if not analysis.get("name"):
            analysis["name"] = topic.get("title", "")

        analyzed.append(analysis)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({
            "analyzed_at": datetime.now().isoformat(),
            "count": len(analyzed),
            "topics": analyzed
        }, f, ensure_ascii=False, indent=2)

    print(f"Loaded {len(analyzed)} analyzed topics -> {output_path}")

    if analyzed:
        scores = [t.get("total_score", 0) for t in analyzed]
        print(f"\nSummary:")
        print(f"  Average score: {sum(scores)/len(scores):.1f}/100")
        print(f"  Highest: {max(scores)}/100")
        print(f"  Lowest:  {min(scores)}/100")


def main():
    parser = argparse.ArgumentParser(description="Tech News Topic Analyzer (Claude Code mode)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--analyze-with-claude", action="store_true",
                       help="Create pending_analysis.json for Claude to fill in")
    group.add_argument("--load-pending", action="store_true",
                       help="Load Claude's completed analysis from pending_analysis.json")
    args = parser.parse_args()

    config = load_config()

    output_dir = config["output_dir"]
    if not os.path.isabs(output_dir):
        output_dir = os.path.join(os.path.dirname(__file__), "..", output_dir)

    pending_path = os.path.join(output_dir, "pending_analysis.json")
    hot_topics_path = os.path.join(output_dir, "hot_topics.json")
    analyzed_path = os.path.join(output_dir, "analyzed_topics.json")

    if args.analyze_with_claude:
        if not os.path.exists(hot_topics_path):
            print(f"Error: hot_topics.json not found at {hot_topics_path}")
            print("Run fetch_hot_topics.py first.")
            sys.exit(1)
        topics = load_hot_topics(hot_topics_path)
        print(f"Loaded {len(topics)} topics from hot_topics.json")
        create_pending_analysis(topics, pending_path)

    elif args.load_pending:
        load_pending_analysis(pending_path, analyzed_path)


if __name__ == "__main__":
    main()
