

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


def merge_triplets(triplets, target):
    possible = [False, False, False]
    for t in triplets:
        if any(t[i] > target[i] for i in range(3)): continue
        for i in range(3):
            if t[i] == target[i]: possible[i] = True
    return all(possible)



if __name__ == "__main__":
    triplets = [[2, 5, 3], [1, 8, 4], [1, 7, 5]]
    target = [2, 7, 5]
    print("Can form target:", merge_triplets(triplets, target))
