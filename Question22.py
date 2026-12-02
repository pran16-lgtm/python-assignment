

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


def midpoint(x1,y1,x2,y2):
    return ((x1+x2)/2, (y1+y2)/2)



if __name__ == "__main__":
    print("Midpoint:", midpoint(0, 0, 4, 4))
