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


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def is_balanced(root):
    def height(node):
        if not node: return 0
        left, right = height(node.left), height(node.right)
        if left == -1 or right == -1 or abs(left-right) > 1: return -1
        return 1 + max(left, right)
    return height(root) != -1



if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print("Is balanced:", is_balanced(root))
