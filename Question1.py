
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


def single_number(nums):
    ans = 0
    for x in nums: ans ^= x
    return ans



if __name__ == "__main__":
    nums = [4, 1, 2, 1, 2]
    print("Single number:", single_number(nums))
