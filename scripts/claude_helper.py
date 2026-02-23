#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Helper - Displays pending analysis tasks for Claude Code to process.

Run this script to show Claude the topics that need analysis.
Claude will then fill in the analysis in pending_analysis.json.

Usage:
  python scripts/claude_helper.py
"""

import json
import os
import sys

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')


def load_config():
    config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")
    default = {"output_dir": "./output"}
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
            for k, v in default.items():
                if k not in cfg:
                    cfg[k] = v
            return cfg
    return default


def main():
    config = load_config()
    output_dir = config["output_dir"]
    if not os.path.isabs(output_dir):
        output_dir = os.path.join(os.path.dirname(__file__), "..", output_dir)

    pending_path = os.path.join(output_dir, "pending_analysis.json")

    if not os.path.exists(pending_path):
        print("pending_analysis.json not found.")
        print("Run: python scripts/analyze_topics.py --analyze-with-claude")
        sys.exit(1)

    with open(pending_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    items = data.get("items", [])
    print(f"=== Pending Analysis: {len(items)} topics ===\n")
    print("Instruction:", data.get("instruction", ""))
    print()

    for i, item in enumerate(items, 1):
        topic = item.get("topic", {})
        print(f"[{i}] {topic.get('title', '')}")
        if topic.get("description"):
            print(f"    Description: {topic['description']}")
        if topic.get("source"):
            print(f"    Source: {topic['source']}")
        if topic.get("ctime"):
            print(f"    Time: {topic['ctime']}")
        if topic.get("url"):
            print(f"    URL: {topic['url']}")
        print()

    print("=" * 50)
    print(f"Pending analysis file: {pending_path}")
    print()
    print("Claude should:")
    print("  1. Search the web for each topic above")
    print("  2. Fill in the 'analysis' object in pending_analysis.json")
    print("  3. Run: python scripts/analyze_topics.py --load-pending")
    print("  4. Run: python scripts/generate_report.py")


if __name__ == "__main__":
    main()
