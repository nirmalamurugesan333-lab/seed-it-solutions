"""
Problem: Q0.27 - Scan Letters Only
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

n=input()
for i in n:
    if i.isalpha():
        print(i,end="")
    else:
        break
