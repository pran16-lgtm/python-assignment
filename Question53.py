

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


def longest_unique_substring(s):
    visited=[False]*26; left=best=0
    for right,ch in enumerate(s):
        idx=ord(ch)-ord('a')
        while visited[idx]:
            visited[ord(s[left])-ord('a')]=False; left+=1
        visited[idx]=True; best=max(best,right-left+1)
    return best



if __name__ == "__main__":
    s = "abcabcbb"
    print("Length of the longest unique substring:", longest_unique_substring(s))
