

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


def calculate_interest(metal, purity, amount, tenure):
    # The assignment PDF does not provide interest rates.
    # Enter the official rates supplied by your instructor/bank here.
    rates = {
        "gold": {18: None, 22: None, 24: None},
        "silver": {925: None, 950: None, 999: None},
        "platinum": {900: None, 950: None, 999: None}
    }
    metal = metal.lower()
    if metal not in rates:
        raise ValueError("Invalid metal type")
    if purity not in rates[metal]:
        raise ValueError("Unsupported purity for the selected metal")
    rate = rates[metal][purity]
    if rate is None:
        raise ValueError("Interest rate is not specified in the PDF. Add the official rate before calculating.")
    interest = amount * rate * tenure
    return interest, rate

if __name__ == "__main__":
    print("The PDF does not provide the interest-rate table.")
    print("Add the official rates in the rates dictionary inside q61_calculate_interest().")
    metal = input("Enter metal (gold/silver/platinum): ").strip().lower()
    try:
        purity = int(input("Enter purity (18/22/24 for gold; 925/950/999 for silver; 900/950/999 for platinum): "))
        amount = float(input("Enter loan amount: "))
        tenure = float(input("Enter tenure in years: "))
        interest, rate = calculate_interest(metal, purity, amount, tenure)
        print("Interest:", interest)
        print("Rate:", rate)
    except (ValueError, TypeError) as error:
        print("Error:", error)
    finally:
        print("Loan interest calculation completed.")
