def binarySearchIterative(arr: list[int], target: int) -> bool:
    '''
    binary search iteratively on sorted list of int

    args:
        sorted list of int
        int to search for

    return: 
        bool - T/F if target is in list or not
    '''
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False

def binarySearchRecursive(arr: list[int], target: int, left: int = 0, right: int | None = None) -> bool:
    '''
    binary search recursively on sorted list of int

    args: 
        sorted list of int
        int to look for
        left bound index for search
        right bound index for search

    return:
        bool - T/F if target is or not in the list
    '''
    
    if right is None:
        right = len(arr) - 1

    if left > right:
        return False
    
    mid = (left + right) // 2
    if arr[mid] == target:
        return True
    elif arr[mid] < target:
        return binarySearchRecursive(arr, target, mid + 1, right)
    else:
        return binarySearchRecursive(arr, target, left, mid - 1)
    
def main() -> None:
    test_list = [1, 2, 4, 6, 8, 12, 156, 200]

    print("iterative tests:")
    print(binarySearchIterative(test_list, 1)) # true
    print(binarySearchIterative(test_list, 12)) # true
    print(binarySearchIterative(test_list, 7)) # false
    print(binarySearchIterative(test_list, 180)) # false

    print("\nrecursive tests:")
    print(binarySearchRecursive(test_list, 1)) # true
    print(binarySearchRecursive(test_list, 4)) # true
    print(binarySearchRecursive(test_list, 134)) # false
    print(binarySearchRecursive(test_list, 202)) # false


if __name__ == "__main__":
    main()