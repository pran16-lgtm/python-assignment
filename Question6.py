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


def reverse_integer(x):
    sign = -1 if x < 0 else 1
    rev = int(str(abs(x))[::-1]) * sign
    return rev if -(2**31) <= rev <= 2**31-1 else 0



if __name__ == "__main__":
    x = -123
    print("Reversed integer:", reverse_integer(x))
