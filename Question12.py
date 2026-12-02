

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


def coin_change(coins, amount):
    dp = [amount+1] * (amount+1); dp[0] = 0
    for a in range(1, amount+1):
        for c in coins:
            if c <= a: dp[a] = min(dp[a], dp[a-c]+1)
    return -1 if dp[amount] > amount else dp[amount]



if __name__ == "__main__":
    coins, amount = [1, 2, 5], 11
    print("Minimum coins:", coin_change(coins, amount))
