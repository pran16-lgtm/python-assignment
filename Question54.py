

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


def getvowels(name):
    for ch in name:
        if ch in "aeiouAEIOU": yield ch



if __name__ == "__main__":
    name = "Priyanka"
    for vowel in getvowels(name): print(vowel)
