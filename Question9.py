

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


def palindromic_substrings(s):
    found = []
    for center in range(2*len(s)-1):
        left, right = center//2, center//2 + center%2
        while left >= 0 and right < len(s) and s[left] == s[right]:
            found.append(s[left:right+1])
            left -= 1; right += 1
    return found



if __name__ == "__main__":
    s = "ababa"
    patterns = palindromic_substrings(s)
    print("Total Count:", len(patterns))
    print("Palindromic Substrings:")
    print("\n".join(patterns))
