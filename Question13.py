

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


def cheapest_flight(n, flights, src, dst, k):
    inf = float('inf'); dist = [inf]*n; dist[src] = 0
    for _ in range(k+1):
        nxt = dist.copy()
        for u,v,w in flights:
            if dist[u] != inf: nxt[v] = min(nxt[v], dist[u]+w)
        dist = nxt
    return -1 if dist[dst] == inf else dist[dst]



if __name__ == "__main__":
    n = 4
    flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
    print("Cheapest price:", cheapest_flight(n, flights, 0, 3, 1))
