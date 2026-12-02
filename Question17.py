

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


def merge_intervals(intervals):
    intervals.sort()
    merged = []
    for start,end in intervals:
        if not merged or start > merged[-1][1]: merged.append([start,end])
        else: merged[-1][1] = max(merged[-1][1], end)
    return merged



if __name__ == "__main__":
    intervals = [[1,3],[2,6],[8,10],[15,18]]
    print("Merged intervals:", merge_intervals(intervals))
