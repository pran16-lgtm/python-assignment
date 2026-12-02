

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


def rat_maze(maze):
    n=len(maze); visited=[[False]*n for _ in range(n)]; path=[]
    def dfs(r,c):
        if not (0<=r<n and 0<=c<n) or maze[r][c]==0 or visited[r][c]: return False
        visited[r][c]=True; path.append((r,c))
        if (r,c)==(n-1,n-1): return True
        for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
            if dfs(r+dr,c+dc): return True
        path.pop(); visited[r][c]=False
        return False
    if n and maze[0][0] and maze[-1][-1] and dfs(0,0):
        result=[[0]*n for _ in range(n)]
        for r,c in path: result[r][c]=1
        return result,path
    return None,None



if __name__ == "__main__":
    maze = [[1,0,0,0],[1,1,0,1],[0,1,0,0],[1,1,1,1]]
    solution, path = rat_maze(maze)
    if solution:
        print("Solution Path:")
        for row in solution: print("".join(map(str,row)))
        print("Coordinates:", path)
    else: print("No solution exists")
