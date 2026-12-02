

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


def trap_rain_water(height):
    left,right = 0,len(height)-1
    leftmax = rightmax = water = 0
    while left < right:
        if height[left] <= height[right]:
            leftmax = max(leftmax,height[left]); water += leftmax-height[left]; left += 1
        else:
            rightmax = max(rightmax,height[right]); water += rightmax-height[right]; right -= 1
    return water



if __name__ == "__main__":
    height = [0,1,0,2,1,0,1,3,2,1,2,1]
    print("Trapped water:", trap_rain_water(height))
