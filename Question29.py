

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


def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n); n = sum(int(c)**2 for c in str(n))
    return n == 1



if __name__ == "__main__":
    print("Is happy number:", is_happy(19))
