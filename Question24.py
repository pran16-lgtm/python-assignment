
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


def closest_pair(points):
    pts = sorted(points)
    def rec(px):
        n = len(px)
        if n <= 3:
            return min((math.dist(px[i],px[j]) for i in range(n) for j in range(i)), default=float('inf'))
        mid = n//2; splitx = px[mid][0]
        d = min(rec(px[:mid]), rec(px[mid:]))
        strip = [p for p in px if abs(p[0]-splitx) < d]
        strip.sort(key=lambda p:p[1])
        for i in range(len(strip)):
            for j in range(i+1, min(i+8,len(strip))):
                d = min(d, math.dist(strip[i],strip[j]))
        return d
    return rec(pts)



if __name__ == "__main__":
    points = [(0,0), (3,4), (1,1), (8,8)]
    print("Closest pair distance:", closest_pair(points))
