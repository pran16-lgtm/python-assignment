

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


def team_allocation(team_size,students=None):
    if students is None:
        students=[("Anita","CSE",85),("Rahul","CSE",78),("Priya","CSE",92),
                  ("Kiran","CSE",80),("Meena","AI",88),("Arun","AI",75),
                  ("Divya","AI",91),("Ravi","Data Science",82),("Sara","Data Science",90),
                  ("John","Data Science",77),("Isha","Cyber Security",86),("Dev","Cyber Security",81)]
    groups=defaultdict(list)
    for name,dept,marks in students: groups[dept].append((name,marks))
    result={}
    for dept,members in groups.items():
        if len(members)>=team_size:
            possible=list(combinations(members,team_size))
            team=random.choice(possible)
            total=reduce(lambda a,b:a+b,[m for _,m in team],0)
            result[dept]={"team":team,"total":total,"average":total/team_size}
    return result



if __name__ == "__main__":
    team_size = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    allocations = team_allocation(team_size)
    print("===== PROJECT TEAM ALLOCATION =====")
    print("Team Size:", team_size)
    for dept, info in allocations.items():
        print("\nDepartment:", dept)
        for i, (name, marks) in enumerate(info["team"], 1): print(f"{i}. {name} - {marks}")
        print("Total Marks:", info["total"])
        print("Average Marks:", f'{info["average"]:.2f}')
