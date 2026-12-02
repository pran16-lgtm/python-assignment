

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


def separate_letters_digits(s):
    return [''.join(c for c in s if c.isalpha()), ''.join(c for c in s if c.isdigit())]



if __name__ == "__main__":
    s = "a1b2c3d4"
    print("Result:", separate_letters_digits(s))
