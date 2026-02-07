import numpy as np
from typing import List, Tuple

def lcs(str1: str, str2: str) -> Tuple[np.ndarray, str]:
    '''
    compute longest common subsequence (lcs) between two strings 
    using dynamic programming with tabs

    args:
        str1 (str): first input string
        str2 (str): second input string

    returns:
        Tuple[np.ndarray, str]:
            a tuple with:
            - 2d numpy array of lcs scores
            - actual lcs string
    '''

    num_rows = len(str1) + 1
    num_cols = len(str2) + 1
    table = np.zeros((num_rows, num_cols), dtype = int)

    # fill up the dp table
    for i in range(1, num_rows):
        for j in range(1, num_cols):
            if str1[i - 1] == str2[j - 1]:
                table[i, j] = table[i - 1, j - 1] + 1
            else:
                table[i, j] = max(table[i - 1, j], table[i, j - 1])

    # backtrack to rebuild lcs string
    i, j = len(str1), len(str2)
    lcs_chars: List[str] = []

    while i > 0 and j > 0:
        if str1[i - 1] == str2[j - 1]:
            lcs_chars.append(str1[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1, j] >= table[i, j - 1]:
            i -= 1
        else:
            j -= 1
    
    lcs_string = ''.join(reversed(lcs_chars))
    return table, lcs_string 

if __name__ == "__main__":
    # Example from handwork
    s1, s2 = "ABAA", "ABABA"
    table, seq = lcs(s1, s2)
    print("Example 1:")
    print(table)
    print("LCS:", seq)

    # Additional test 1
    s1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ"
    s2 = "ACEGIKMOPQRTVXYZABDFHJLNQSUWXYZABCEFHIKMNPRSTUVXYZ"
    table, seq = lcs(s1, s2)
    print("\nTest 1 LCS:", seq)

    # Additional test 2
    s1 = "AGGTABCDEFGHIJKLMNOPQRSTUVWXYZBCDEFGHIJKLMNOPQABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ"
    s2 = "GXTXAYBCDEFGHIJKLMNOPQRSTUVWXYZBCDEFGHIJKLMNOPQABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ"
    table, seq = lcs(s1, s2)
    print("\nTest 2 LCS:", seq)

    # Additional test 3
    s1 = "The quick brown fox jumps over the lazy dog and runs through the forest with great speed and agility"
    s2 = "The fast brown fox leaps over the sleeping dog and races through the dense forest with incredible speed"
    table, seq = lcs(s1, s2)
    print("\nTest 3 LCS:", seq)