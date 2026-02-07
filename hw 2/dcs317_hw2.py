from enum import Enum
from random import random

class PivotType(Enum):
    LAST = 0
    RANDOM = 1
    MEDIAN_OF_THREE = 2

def partition(og_list: list[int], low: int, hi: int, pivot_type: PivotType) -> int:
    '''
    lomuto partition
    puts pivot (far right number) in the correct position and puts smaller values 
    to left and greater on the right

    return:
    final pivot index
    '''
    pickPivot(og_list, low, hi, type_)
    pivot = og_list[hi]
    i = low - 1 # index of smaller elements
    
    for j in range(low, hi):
        if og_list[j] <= pivot:
            i += 1
            og_list[i], og_list[j] = og_list[j], og_list[i] # swap 

    # put pivot in the right place
    og_list[i+1], og_list[hi] = og_list[hi], og_list[i + 1]
    return i + 1

def quicksort(og_list: list[int], low: int, hi: int, pivot_type: PivotType) -> None:
    '''
    recursive quicksort
    sorts list in place between indices low and hi
    '''
    if low < hi:
        p = partition(og_list, low, hi)
        quicksort(og_list, low, p - 1)
        quicksort(og_list, p + 1, hi)

def timsort(list_: list[int], low: int, hi: int, pivot_type: PivotType) -> None:
    p = partition(list_, low, hi)
    
    
def pickPivot(list_: list[int], low: int, hi: int, type_: PivotType) -> int:
    if type_ == PivotType.MEDIAN_OF_THREE:
        mid = low + (hi - low) // 2
        if list_
    if type_ == PivotType.LAST: return
    if type_ == PivotType.RANDOM:
        index = random.randint(low, hi)

def main():
    test_lists = [
        [11, 3, 2, 6, 1, 8],
        [5, 1, 2, 13],
        [6, 1, 9, 4, 45, 2, 123, 1],
        [1],
        [],
        [4, 3, 2, 1, 7, 11],
    ]

    for i in test_lists:
        print("original: ", i)
        if i: # non-empty
            quicksort(i, 0, len(i) - 1)
        print("sorted: ", i)
        print("\n")

    type_ = PivotType.LAST
    
if __name__ == "__main__":
    main()
