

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


class Printer:
    def __init__(self,capacity,mode,printer_type):
        self.capacity=capacity; self.mode=mode; self.printer_type=printer_type
    def __str__(self):
        return f"Capacity={self.capacity}, Mode={self.mode}, Type={self.printer_type}"

def printers():
    printers=[Printer(20,"Color","Inkjet"),Printer(30,"Mono","Laser"),Printer(15,"Color","Multifunction")]
    return [(f"printer{i+1}",p,id(p),str(p)) for i,p in enumerate(printers)]



if __name__ == "__main__":
    for name, printer, identity, details in printers():
        print(name, ":", details)
        print("Object identity:", identity)
