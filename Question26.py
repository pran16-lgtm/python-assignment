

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


def sum_unique(nums):
    counts = Counter(nums)
    unique = [x for x in nums if counts[x] == 1]
    return unique, sum(unique)



if __name__ == "__main__":
    nums = [1, 3, 2, 3, 2, 4]
    unique, total = sum_unique(nums)
    print("Unique elements:", unique)
    print("Sum:", total)
