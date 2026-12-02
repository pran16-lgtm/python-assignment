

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


def number_of_1_bits(n):
    count = 0
    while n:
        n &= n-1; count += 1
    return count



if __name__ == "__main__":
    n = 11
    print("Number of 1 bits:", number_of_1_bits(n))
