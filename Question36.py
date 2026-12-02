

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


def generate_parentheses(n):
    out = []
    def backtrack(cur,opened,closed):
        if len(cur) == 2*n: out.append(cur); return
        if opened < n: backtrack(cur+'(',opened+1,closed)
        if closed < opened: backtrack(cur+')',opened,closed+1)
    backtrack('',0,0)
    return out



if __name__ == "__main__":
    print("Parentheses:", generate_parentheses(3))
