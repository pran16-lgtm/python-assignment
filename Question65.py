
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


class MovieTicket:
    def __init__(self,movie_name,theatre,seat_number):
        self.movie_name=movie_name; self.theatre=theatre; self.seat_number=seat_number
    def __str__(self):
        return f"{self.movie_name} | {self.theatre} | Seat {self.seat_number}"

def movie_tickets():
    return [MovieTicket("Kantara","PVR Cinemas","A1"),
            MovieTicket("KGF","INOX","B5"),
            MovieTicket("Charlie 777","Cinepolis","C3")]



if __name__ == "__main__":
    tickets = movie_tickets()
    for index, ticket in enumerate(tickets, 1):
        print(f"Ticket {index}: {ticket}")
