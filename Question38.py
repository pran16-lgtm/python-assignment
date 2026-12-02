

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


def max_area(height):
    l,r=0,len(height)-1; ans=0
    while l<r:
        ans=max(ans,(r-l)*min(height[l],height[r]))
        if height[l]<height[r]: l+=1
        else: r-=1
    return ans



if __name__ == "__main__":
    height = [1,8,6,2,5,4,8,3,7]
    print("Maximum water area:", max_area(height))
