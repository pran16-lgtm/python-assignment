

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


def missing_number(nums):
    n = len(nums)
    return n*(n+1)//2 - sum(nums)



if __name__ == "__main__":
    nums = [3, 0, 1]
    print("Missing number:", missing_number(nums))
