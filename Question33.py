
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


def plus_one(digits):
    for i in range(len(digits)-1,-1,-1):
        if digits[i] < 9:
            digits[i] += 1; return digits
        digits[i] = 0
    return [1] + digits



if __name__ == "__main__":
    digits = [9, 9, 9]
    print("After plus one:", plus_one(digits))
