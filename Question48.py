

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


def palindrome_decorator(num):
    def decorator(func):
        def wrapper(value):
            result=func(value)
            return f"{value} is {'a Palindrome' if result else 'Not a Palindrome'}"
        return wrapper
    @decorator
    def check(value): return str(value)==str(value)[::-1]
    return check(num)



if __name__ == "__main__":
    num = 121
    print(palindrome_decorator(num))
