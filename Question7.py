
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


def minimize_zero_run(L, K):
    all_strings = []
    for ones in combinations(range(L), K):
        chars = ['0'] * L
        for i in ones: chars[i] = '1'
        all_strings.append(''.join(chars))
    def longest_zero(s):
        return max((len(run) for run in s.split('1')), default=0)
    if not all_strings: all_strings = ['0' * L] if K == 0 else ['1' * L]
    scores = [(s, longest_zero(s)) for s in all_strings]
    best = min(v for _, v in scores)
    return scores, [s for s,v in scores if v == best], best



if __name__ == "__main__":
    L, K = 4, 2
    scores, optimal, minimum = minimize_zero_run(L, K)
    print("Possible Strings:")
    for value, score in scores: print(value, "-> max zeros =", score)
    print("Optimal Arrangement(s):", ", ".join(optimal))
    print("Minimum Longest Zero Block:", minimum)
