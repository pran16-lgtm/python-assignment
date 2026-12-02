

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

def invert_tree(root):
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root



if __name__ == "__main__":
    root = TreeNode(4, TreeNode(2), TreeNode(7))
    root = invert_tree(root)
    print("Inverted root children:", root.left.val, root.right.val)
