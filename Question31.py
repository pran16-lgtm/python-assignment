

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


def card_probabilities(cards):
    n = len(cards)
    ace = sum(c[:-1] == 'A' for c in cards)
    face = sum(c[:-1] in {'J','Q','K'} for c in cards)
    red = sum(c[-1] in {'H','D'} for c in cards)
    black = sum(c[-1] in {'C','S'} for c in cards)
    counts = {'Face':face,'Red':red,'Ace':ace}
    highest = max(counts.values())
    most = [name for name,count in counts.items() if count == highest]
    return {'P(Ace)':ace/n,'P(Face)':face/n,'P(Red)':red/n,
            'Most Frequent Category':most,'P(Black)':black/n}



if __name__ == "__main__":
    cards = ["AH","10D","KC","QS","2H","JD","7C","KH"]
    print(card_probabilities(cards))
