"""
Problem: Q0.21 - Format Two Numbers with Width Padding
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-18
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

a,b=map(int,input().split())
print(f"{a:05d}")
print(f"{b:5d}")
