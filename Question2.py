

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


def palindromes_in_range(m, n):
    return [x for x in range(m, n + 1) if str(x) == str(x)[::-1]]



if __name__ == "__main__":
    m, n = 10, 50
    print("Palindromes:", palindromes_in_range(m, n))
