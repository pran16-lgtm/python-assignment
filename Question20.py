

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


def word_break_all(s, wordDict):
    words = set(wordDict); memo = {}
    def parts(i):
        if i == len(s): return [[]]
        if i in memo: return memo[i]
        result = []
        for j in range(i+1, len(s)+1):
            word = s[i:j]
            if word in words:
                result.extend([[word] + rest for rest in parts(j)])
        memo[i] = result
        return result
    ways = parts(0)
    return bool(ways), [' '.join(x) for x in ways]



if __name__ == "__main__":
    s = "catsanddog"
    words = ["cat", "cats", "and", "sand", "dog"]
    possible, sentences = word_break_all(s, words)
    print("Can be segmented:", possible)
    print("Valid sentences:", sentences)
