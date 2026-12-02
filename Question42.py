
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


def house_robber(nums):
    prev2=prev1=0
    for x in nums: prev2,prev1=prev1,max(prev1,prev2+x)
    return prev1



if __name__ == "__main__":
    nums = [2, 7, 9, 3, 1]
    print("Maximum money:", house_robber(nums))
