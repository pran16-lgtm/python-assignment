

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


def max_product(nums):
    best = high = low = nums[0]
    for x in nums[1:]:
        if x < 0: high, low = low, high
        high, low = max(x, high*x), min(x, low*x)
        best = max(best, high)
    return best



if __name__ == "__main__":
    nums = [2, 3, -2, 4]
    print("Maximum product:", max_product(nums))
