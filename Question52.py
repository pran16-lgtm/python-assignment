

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


def clean_csv_to_json(raw_data=None,output_file="cleaned_data.json"):
    if raw_data is None:
        raw_data=("Name,Age,Salary,Join Date\nAlice, 30, 95000, 2015-03-01\n"
                  "Bob, , 60000, 2018-07-15\nCharlie, 35, Unknown, 2024-02-01\n"
                  "Diana, 40, 110000, 2021-11-03")
    rows=list(csv.DictReader(raw_data.splitlines()))
    cleaned=[]
    for row in rows:
        row={k.strip():v.strip() for k,v in row.items()}
        try:
            if not row.get("Age") or not row.get("Salary") or row["Salary"].lower()=="unknown": continue
            cleaned.append({"name":row["Name"],"age":int(row["Age"]),
                            "salary":float(row["Salary"]),"join_date":row["Join Date"]})
        except (ValueError,KeyError): continue
    with open(output_file,"w",encoding="utf-8") as f: json.dump(cleaned,f,indent=2)
    return cleaned



if __name__ == "__main__":
    cleaned_records = clean_csv_to_json()
    print("Cleaned records:")
    print(json.dumps(cleaned_records, indent=2))
    print("Saved to cleaned_data.json")
