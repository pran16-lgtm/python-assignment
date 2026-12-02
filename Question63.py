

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


def coin_toss(guess):
    guess=guess.strip().lower()
    if guess not in ("heads","tails"): raise ValueError("Enter heads or tails")
    toss=random.choice(("heads","tails"))
    return toss, toss==guess



if __name__ == "__main__":
    guess = input("Predict heads or tails: ").strip().lower()
    try:
        toss, result = coin_toss(guess)
        print("Toss:", toss)
        print("Result:", result)
    except ValueError as error: print("Error:", error)
