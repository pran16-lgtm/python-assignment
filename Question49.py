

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


def cumulative_average(numbers):
    values=[]
    def add_and_average(x):
        values.append(x)
        return sum(values)/len(values)
    return [add_and_average(x) for x in numbers]



if __name__ == "__main__":
    numbers = [10, 20, 30, 40]
    for average in cumulative_average(numbers): print("Cumulative Average:", average)
