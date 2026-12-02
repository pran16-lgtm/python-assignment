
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


def sudoku(board):
    def valid(r,c,ch):
        for i in range(9):
            if board[r][i]==ch or board[i][c]==ch: return False
        br,bc=3*(r//3),3*(c//3)
        return all(board[i][j]!=ch for i in range(br,br+3) for j in range(bc,bc+3))
    for r in range(9):
        for c in range(9):
            ch=board[r][c]
            if ch!='.':
                board[r][c]='.'
                ok=valid(r,c,ch)
                board[r][c]=ch
                if not ok: return False, f"Duplicate {ch} in row, column, or 3x3 box", board
    def solve():
        for r in range(9):
            for c in range(9):
                if board[r][c]=='.':
                    for ch in '123456789':
                        if valid(r,c,ch):
                            board[r][c]=ch
                            if solve(): return True
                            board[r][c]='.'
                    return False
        return True
    return (True,"Solved",board) if solve() else (False,"No solution",board)



if __name__ == "__main__":
    board = [list(row) for row in ["53..7....","6..195...",".98....6.","8...6...3","4..8.3..1","7...2...6",".6....28.","...419..5","....8..79"]]
    solved, message, board = sudoku(board)
    print(message)
    for row in board: print("".join(row))
