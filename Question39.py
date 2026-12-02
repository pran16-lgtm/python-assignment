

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


def matrix_chain(p):
    n=len(p)-1
    dp=[[0]*(n+1) for _ in range(n+1)]
    split=[[0]*(n+1) for _ in range(n+1)]
    for length in range(2,n+1):
        for i in range(1,n-length+2):
            j=i+length-1; dp[i][j]=float('inf')
            for k in range(i,j):
                cost=dp[i][k]+dp[k+1][j]+p[i-1]*p[k]*p[j]
                if cost<dp[i][j]: dp[i][j]=cost; split[i][j]=k
    def par(i,j):
        if i==j: return f"A{i}"
        k=split[i][j]
        return f"({par(i,k)} x {par(k+1,j)})"
    steps=[]
    def sequence(i,j):
        if i==j: return f"A{i}",p[i-1],p[i]
        k=split[i][j]
        left,lr,lc=sequence(i,k); right,rr,rc=sequence(k+1,j)
        steps.append(f"{left} x {right}: {lr}x{lc}x{rc} = {lr*lc*rc}")
        return f"({left}x{right})",lr,rc
    parenthesization=par(1,n); sequence(1,n)
    return dp[1][n],parenthesization,steps



if __name__ == "__main__":
    dimensions = [10, 30, 5, 60]
    cost, order, steps = matrix_chain(dimensions)
    print("Minimum multiplication cost:", cost)
    print("Optimal parenthesization:", order)
    print("Multiplication sequence:")
    for step in steps: print(step)
