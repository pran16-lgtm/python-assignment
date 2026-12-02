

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


def spiral_order(matrix):
    top,bottom,left,right = 0,len(matrix)-1,0,len(matrix[0])-1
    out=[]
    while top<=bottom and left<=right:
        out += matrix[top][left:right+1]; top += 1
        for i in range(top,bottom+1): out.append(matrix[i][right])
        right -= 1
        if top<=bottom: out += matrix[bottom][left:right+1][::-1]; bottom -= 1
        if left<=right:
            for i in range(bottom,top-1,-1): out.append(matrix[i][left])
            left += 1
    return out



if __name__ == "__main__":
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    print("Spiral order:", spiral_order(matrix))
