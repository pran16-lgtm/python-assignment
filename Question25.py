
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


def trailing_binary_zeros(n):
    if n == 0: return 0
    return (n & -n).bit_length()-1



if __name__ == "__main__":
    n = 12
    print("Trailing binary zeros:", trailing_binary_zeros(n))
