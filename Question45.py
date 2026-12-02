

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


def climb_stairs(n):
    patterns=[]
    def gen(rem,path):
        if rem==0: patterns.append(path); return
        if rem>=1: gen(rem-1,path+[1])
        if rem>=2: gen(rem-2,path+[2])
    gen(n,[])
    return len(patterns),['+'.join(map(str,p)) for p in patterns]



if __name__ == "__main__":
    count, patterns = climb_stairs(4)
    print("Total Ways:", count)
    print("Patterns:")
    print("\n".join(patterns))
