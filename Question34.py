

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


def transform_substring(s,sub):
    i = s.find(sub)
    if i < 0: raise ValueError("substring not found")
    changed = ''.join('z' if c == 'a' else chr(ord(c)-1) for c in sub)
    return s[:i] + changed + s[i+len(sub):]



if __name__ == "__main__":
    s, sub = "hackerrank", "hack"
    print("Transformed string:", transform_substring(s, sub))
