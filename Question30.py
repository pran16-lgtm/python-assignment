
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


def set_matrix_zeroes(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_row = any(matrix[0][j] == 0 for j in range(cols))
    first_col = any(matrix[i][0] == 0 for i in range(rows))
    for i in range(1,rows):
        for j in range(1,cols):
            if matrix[i][j] == 0: matrix[i][0] = matrix[0][j] = 0
    for i in range(1,rows):
        for j in range(1,cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0: matrix[i][j] = 0
    if first_row:
        for j in range(cols): matrix[0][j] = 0
    if first_col:
        for i in range(rows): matrix[i][0] = 0
    return matrix



if __name__ == "__main__":
    matrix = [[1,1,1],[1,0,1],[1,1,1]]
    print("Updated matrix:", set_matrix_zeroes(matrix))
