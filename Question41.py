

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


def find_words(board,words):
    trie={}
    for word in words:
        node=trie
        for ch in word: node=node.setdefault(ch,{})
        node['$']=word
    m,n=len(board),len(board[0]); found=set()
    def dfs(r,c,node):
        ch=board[r][c]
        if ch not in node: return
        nxt=node[ch]
        if '$' in nxt: found.add(nxt['$'])
        board[r][c]='#'
        for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr,nc=r+dr,c+dc
            if 0<=nr<m and 0<=nc<n and board[nr][nc]!='#':
                dfs(nr,nc,nxt)
        board[r][c]=ch
    for i in range(m):
        for j in range(n): dfs(i,j,trie)
    return sorted(found)



if __name__ == "__main__":
    board = [list(row) for row in ["oaan","etae","ihkr","iflv"]]
    words = ["oath","pea","eat","rain"]
    print("Words found:", find_words(board, words))
