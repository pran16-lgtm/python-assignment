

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


class InvalidMarksError(Exception): pass

def store_student_record(name,marks,filename="student_records.txt"):
    assert name.strip(), "Student name cannot be empty"
    try:
        value=float(marks)
    except ValueError:
        raise ValueError("Marks must be numeric")
    if not 0<=value<=100: raise InvalidMarksError("Marks must be between 0 and 100")
    with open(filename,"a",encoding="utf-8") as f: f.write(f"{name.strip()}, {value:g}\n")
    return True



if __name__ == "__main__":
    print("Student Marks Management System")
    while True:
        name = input("Enter student name: ")
        marks = input("Enter marks (0-100): ")
        try:
            store_student_record(name, marks)
            print("Record saved successfully.")
        except (AssertionError, ValueError, InvalidMarksError) as error:
            print("Error:", error)
        finally:
            print("Record processing completed.")
        again = input("Enter another record? (yes/no): ").strip().lower()
        if again != "yes": break
