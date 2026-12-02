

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


def sum_cubes(a,b):
    return sum(x**3 for x in range(a,b+1))



if __name__ == "__main__":
    print("Sum of cubes:", sum_cubes(4, 9))
