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


def decode_ways(s):
    memo = {}
    def solve(i):
        if i == len(s): return [""]
        if s[i] == "0": return []
        if i in memo: return memo[i]
        out = [chr(64 + int(s[i])) + tail for tail in solve(i+1)]
        if i+1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
            out += [chr(64 + int(s[i:i+2])) + tail for tail in solve(i+2)]
        memo[i] = out
        return out
    decoded = solve(0)
    return len(decoded), decoded



if __name__ == "__main__":
    s = "226"
    count, decoded = decode_ways(s)
    print("Total Ways:", count)
    print("Decoded Strings:")
    print("\n".join(decoded) if decoded else "None")
