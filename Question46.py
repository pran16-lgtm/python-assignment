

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


def filter_characters(target,reference):
    remove=set(reference)
    return ''.join(ch for ch in target if ch not in remove)



if __name__ == "__main__":
    target, reference = "programming", "grm"
    print("Result:", filter_characters(target, reference))
