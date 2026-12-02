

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


def move_zeros(nums):
    return [x for x in nums if x!=0]+[x for x in nums if x==0]



if __name__ == "__main__":
    values = [0, 1, 0, 2, 0, 3]
    print("After moving zeros:", move_zeros(values))
