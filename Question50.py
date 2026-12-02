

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


def filter_le_20(nums):
    def decorate(func):
        def wrapper(values): return list(filter(lambda x:x<=20,func(values)))
        return wrapper
    @decorate
    def identity(values): return values
    return identity(nums)



if __name__ == "__main__":
    nums = [5, 10, 23, 40, 8]
    print("Filtered list:", filter_le_20(nums))
