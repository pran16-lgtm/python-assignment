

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


def student_performance():
    students={"Tarun":[82,91,78],"Karthik":[65,72,68],"Chadrika":[91,95,89],
              "Trisha":[76,81,79],"Atul":[88,84,92]}
    averages={name:sum(marks)/len(marks) for name,marks in students.items()}
    highest=max(averages,key=averages.get)
    selected=random.choice(list(students))
    grades=Counter("A" if a>=90 else "B" if a>=80 else "C" if a>=70 else "D" for a in averages.values())
    total=reduce(lambda a,b:a+b,[m for marks in students.values() for m in marks],0)
    return averages,highest,selected,date.today(),grades,total



if __name__ == "__main__":
    averages, highest, selected, today, grades, total = student_performance()
    print("Student averages:", averages)
    print("Highest average:", highest, "-", averages[highest])
    print("Randomly selected student:", selected)
    print("Current date:", today)
    print("Grade classification:", grades)
    print("Total marks:", total)
