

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


def rotate_image(matrix):
    n=len(matrix)
    for i in range(n):
        for j in range(i+1,n): matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
    for row in matrix: row.reverse()
    return matrix



if __name__ == "__main__":
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    print("Rotated matrix:", rotate_image(matrix))
