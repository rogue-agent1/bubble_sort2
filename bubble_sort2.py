#!/usr/bin/env python3
"""Bubble sort — O(n²) with early termination."""
import sys, random
def bubble_sort(arr):
    n = len(arr); passes = 0
    for i in range(n):
        swapped = False; passes += 1
        for j in range(n-i-1):
            if arr[j] > arr[j+1]: arr[j], arr[j+1] = arr[j+1], arr[j]; swapped = True
        if not swapped: break
    return passes
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*5), n)
    p = bubble_sort(arr)
    print(f"Sorted {n} items in {p} passes: {arr[:15]}")
