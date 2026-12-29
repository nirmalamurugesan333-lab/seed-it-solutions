"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

n=input()
arr=list(map(int,input().split()))
count=0
m=0
for i in arr:
  if i>m:
    count+=1
    m=i
print(count)
