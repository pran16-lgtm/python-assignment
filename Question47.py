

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


def sum_odds(nums):
    regular=sum(x for x in nums if x%2)
    comprehension=sum([x for x in nums if x%2])
    def odd_sum(values): return sum(x for x in values if x%2)
    return regular,comprehension,odd_sum(nums)



if __name__ == "__main__":
    nums = [1,2,3,4,5,6]
    a, b, c = sum_odds(nums)
    print("Using regular function parameter:", a)
    print("Using list comprehension:", b)
    print("Using user-defined function:", c)
