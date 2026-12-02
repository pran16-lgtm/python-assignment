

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


def file_directory_management():
    path=os.path.join("My_Project","assignments","task1")
    os.makedirs(path,exist_ok=True)
    file_path=os.path.join(path,"sample.py")
    with open(file_path,"w",encoding="utf-8") as f: f.write("print('Python Assignment')\n")
    total=0
    for root,dirs,files in os.walk("My_Project"):
        for name in files: total+=os.path.getsize(os.path.join(root,name))
    return {"cwd":os.getcwd(),"cwd_bytes":os.getcwdb(),"is_dir":os.path.isdir(path),
            "total_size":total,"access_time":time.ctime(os.path.getatime(file_path)),
            "modified_time":time.ctime(os.path.getmtime(file_path)),
            "contents":os.listdir(path)}



if __name__ == "__main__":
    info = file_directory_management()
    print("Current Working Directory:", info["cwd"])
    print("Byte String Format:", info["cwd_bytes"])
    print("Directory exists:", info["is_dir"])
    print("total_size:", info["total_size"], "bytes")
    print("access time:", info["access_time"])
    print("Last modified time:", info["modified_time"])
    print("list of files in the directory:", info["contents"])
