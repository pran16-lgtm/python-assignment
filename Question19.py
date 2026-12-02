

from collections import Counter, defaultdict, deque
from functools import reduce
from itertools import combinations
from heapq import heappush, heappop
from datetime import date
import csv
import json
import os
import time
import random
import sys
import math


def smallest_sufficient_team(req_skills, people):
    index = {s:i for i,s in enumerate(req_skills)}
    target = (1 << len(req_skills)) - 1
    dp = {0: []}
    for i, person in enumerate(people):
        mask = 0
        for skill in person:
            if skill in index: mask |= 1 << index[skill]
        for old, team in list(dp.items()):
            new = old | mask
            if new not in dp or len(dp[new]) > len(team)+1:
                dp[new] = team + [i]
    return dp[target]



if __name__ == "__main__":
    req_skills = ["java", "python", "sql"]
    people = [["java"], ["python"], ["sql"], ["java", "sql"]]
    print("Smallest sufficient team:", smallest_sufficient_team(req_skills, people))
