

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


def numpy_insert(position,value):
    try:
        import numpy as np
    except ImportError as exc:
        raise ImportError("Install NumPy with: python -m pip install numpy") from exc
    if not value.isdigit(): raise ValueError("Only whole-number digits are allowed")
    arr=np.array([10,20,30,40,50],dtype=int)
    if not 0<=position<=len(arr): raise IndexError("Insertion position must be from 0 to array length")
    return np.insert(arr,position,int(value))



if __name__ == "__main__":
    import numpy as np
    print("Original array: [10 20 30 40 50]")
    try:
        position = int(input("Enter insertion position (0-5): "))
        value = input("Enter new integer sensor reading: ")
        result = numpy_insert(position, value)
        print("Updated array:", result)
    except (ValueError, IndexError, ImportError) as error:
        print("Error:", error)
    finally:
        print("Sensor reading insertion process completed.")
