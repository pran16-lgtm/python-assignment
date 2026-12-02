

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


def is_anagram(s,t):
    return Counter(s) == Counter(t)



if __name__ == "__main__":
    print("Is anagram:", is_anagram("anagram", "nagaram"))
