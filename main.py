#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the apology to /output/entry.txt (stdlib only).
"""
import os

LINE = "I'm sorry I knocked your coffee onto the keyboard, but I had already claimed that warm rectangle as my bed, and you were the one who put a drink on my mattress."

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate needs 1-200"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
