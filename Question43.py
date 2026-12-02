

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


def euler_path(n,edges):
    adj=[[] for _ in range(n)]; degree=[0]*n
    for eid,(u,v) in enumerate(edges):
        adj[u].append((v,eid)); adj[v].append((u,eid)); degree[u]+=1; degree[v]+=1
    odd=[i for i,d in enumerate(degree) if d%2]
    nonzero=[i for i,d in enumerate(degree) if d]
    if len(odd) not in (0,2): return False,degree,odd,None
    if not edges: return True,degree,odd,[0] if n else []
    start=odd[0] if odd else nonzero[0]
    seen={start}; stack=[start]
    while stack:
        u=stack.pop()
        for v,_ in adj[u]:
            if v not in seen: seen.add(v); stack.append(v)
    if any(v not in seen for v in nonzero): return False,degree,odd,None
    used=[False]*len(edges); pos=[0]*n; stack=[start]; path=[]
    while stack:
        u=stack[-1]
        while pos[u]<len(adj[u]) and used[adj[u][pos[u]][1]]: pos[u]+=1
        if pos[u]==len(adj[u]): path.append(stack.pop())
        else:
            v,eid=adj[u][pos[u]]; pos[u]+=1
            if not used[eid]: used[eid]=True; stack.append(v)
    path=path[::-1]
    return (len(path)==len(edges)+1),degree,odd,path if len(path)==len(edges)+1 else None



if __name__ == "__main__":
    n = 4
    edges = [[0,1],[1,2],[2,0],[1,3]]
    exists, degrees, odd, path = euler_path(n, edges)
    print("Euler Path Exists:", exists)
    print("Node Degrees:", degrees)
    print("Odd Degree Nodes:", odd)
    print("Start Node:", path[0] if path else None)
    print("Euler Path:", " -> ".join(map(str,path)) if path else "None")
