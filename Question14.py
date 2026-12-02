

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


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def merge_k_lists(lists):
    heap, counter = [], 0
    for node in lists:
        if node:
            heappush(heap, (node.val, counter, node)); counter += 1
    dummy = tail = ListNode()
    while heap:
        _, _, node = heappop(heap)
        tail.next = node; tail = tail.next
        if node.next:
            heappush(heap, (node.next.val, counter, node.next)); counter += 1
    return dummy.next



if __name__ == "__main__":
    def make_list(values):
        dummy = tail = ListNode()
        for value in values:
            tail.next = ListNode(value); tail = tail.next
        return dummy.next
    lists = [make_list([1,4,5]), make_list([1,3,4]), make_list([2,6])]
    head = merge_k_lists(lists)
    result = []
    while head: result.append(head.val); head = head.next
    print("Merged list:", result)
