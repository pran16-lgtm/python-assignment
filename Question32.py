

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


def toggle_kth_bit(n,k):
    return n ^ (1 << (k-1))



if __name__ == "__main__":
    n, k = 5, 1
    print("After toggling bit:", toggle_kth_bit(n, k))
