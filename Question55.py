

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


class NumberIterator:
    def __init__(self,start=0.0,stop=1.0,step=0.25):
        self.current=start; self.stop=stop; self.step=step
    def __iter__(self): return self
    def __next__(self):
        if self.current > self.stop + 1e-9: raise StopIteration
        value=round(self.current,10); self.current+=self.step
        return value

class NumberIterator:
    def __init__(self,start=0.0,stop=1.0,step=0.25):
        self.current=start; self.stop=stop; self.step=step
    def __iter__(self): return self
    def __next__(self):
        if self.current > self.stop + 1e-9: raise StopIteration
        value=round(self.current,10); self.current+=self.step
        return value



if __name__ == "__main__":
    iterator = NumberIterator(start=0.0, stop=1.0, step=0.25)
    for value in iterator: print(value)
