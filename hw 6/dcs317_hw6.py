from typing import List, Tuple
import sys

ScoreTable = List[List[int]]
Scores = Tuple[int, int, int]

# needleman-wunsch -- global alignment
def nw(s1: str, s2: str, scores: Scores) -> Tuple[ScoreTable, int]:
    '''
    parameters:
    s1, s2: str
        sequences to align (s1 match to rows)
    scores: (match, mismatch, gap)
        int scores, gap is neg or penalty is zero

    return:
        table: 2D list of ints sized (len(s1) + 1) x (len(s2) + 1)
        max_score: bottom-right score (global alignment score)
    '''

    match, mismatch, gap = scores
    n = len(s1)
    m = len(s2)
    # init table
    table: ScoreTable = [[0] * (m + 1) for _ in range (n + 1)]
    # first row/col w cumulative gap penalty
    for i in range(1, n + 1):
        table[i][0] = table[i - 1][0] + gap
    for j in range(1, m + 1):
        table[0][j] = table[0][j - 1] + gap
    # fill table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diag = table[i - 1][j - 1] + (match if s1[i - 1] == s2[j - 1] else mismatch)
            up = table[i - 1][j] + gap
            left = table[i][j - 1] + gap
            table[i][j] = max(diag, up, left)
    return table, table[n][m]


# smith-waterman local alignment table builder
def sw(s1: str, s2: str, scores: Scores) -> Tuple[ScoreTable, int, Tuple[int, int]]:
    '''
    returns:
        table: (len(s1) + 1) x (len(s2) + 1)
        max_score: max val anywhere in table
        (row, col): one location of max score (first found)
    '''

    match, mismatch, gap = scores
    n = len(s1)
    m = len(s2)
    table: ScoreTable = [[0] * (m + 1) for _ in range(n + 1)]
    max_score = 0
    max_pos = (0, 0)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diag = table[i - 1][j - 1] + (match if s1[i - 1] == s2[j - 1] else mismatch)
            up = table[i - 1][j] + gap
            left = table[i][j - 1] + gap
            val = max(0, diag, up, left)
            table[i][j] = val
            if val > max_score:
                max_score = val
                max_pos = (i, j)
    return table, max_score, max_pos

def backtrack(table: ScoreTable, scores: Scores, s1: str, s2: str) -> Tuple[List[Tuple[int, int]], str, str]:
    '''
    backtrack single optimal global alignment from nw table
    parameters:
        table: table from nw
        scores: match, mismatch, or gap
        s1, s2: original seq

    returns:
        path: list of (row, col) from (0, 0) to (len(s1), len(s2))
        aligned_s1, aligned_s2: str with "-" for gaps
        align_string: same length as aligned seq. "|" is match, "x" is mismatch, "-" is gap
    '''

    match, mismatch, gap = scores
    i = len(s1)
    j = len(s2)
    path_rev: List[Tuple[int, int]] = []
    a1_rev: List[str] = []
    a2_rev: List[str] = []
    align_rev: List[str] = []

    # work back from bottom-right -> (0, 0)
    while not (i == 0 and j == 0):
        path_rev.append((i, j))
        current = table[i][j]
        # check diag
        if i > 0 and j > 0:
            expected = table[i - 1][j - 1] + (match if s1[i - 1] == s2[j - 1] else mismatch)
            if expected == current:
                # diag move
                a1_rev.append(s1[i - 1])
                a2_rev.append(s2[j - 1])
                align_rev.append("|" if s1[i - 1] == s2[j - 1] else "x")
                i -= 1
                j -= 1
                continue
        # check up gap in s2 -> insert gap in 2nd seq when reconstructing 
        if i > 0:
            expected = table[i - 1][j] + gap
            if expected == current:
                a1_rev.append(s1[i - 1])
                a2_rev.append("-")
                align_rev.append("-")
                i -= 1
                continue
        # check left gap in s1
        if j > 0:
            expected = table[i][j - 1] + gap
            if expected == current:
                a1_rev.append("-")
                a2_rev.append(s2[j - 1])
                align_rev.append("-")
                j -= 1
                continue
        # if none matched -- break to avoid loop
        raise RuntimeError("Backtrack: no predecessor found")
    
    # origin
    path_rev.append((0, 0))
    # reverse to get poath from (0, 0) to (n, m)
    path = list(reversed(path_rev))
    aligned_s1 = "".join(reversed(a1_rev))
    aligned_s2 = "".join(reversed(a2_rev))
    align_string = "".join(reversed(align_rev))
    return path, aligned_s1, align_string, aligned_s2


def backtrackAll(
        table: ScoreTable,
        row: int,
        col: int,
        cur_s1: str,
        cur_s2: str,
        cur_align: str,
        scores: Scores,
        og_s1: str,
        og_s2: str
) -> List[Tuple[str, str, str]]:
    '''
    recursive backtrack to enumerate all topimal global alignments
    parameters:
        table: completed nw score table
        row, col: current row/col in table (start with len(og_s1), len(og_s2))
        cur_s1, cur_s2, cur_align: str built so far (backwards)
        scores: match, mismatch, gap
        og_s1, og_s2: original seq
    '''

    match, mismatch, gap = scores
    results: List[Tuple[str, str, str]] = []
    # base case
    if row == 0 and col == 0:
        # reverse current built string to forward
        results.append((cur_s1[:: - 1], cur_align[:: - 1], cur_s2[:: - 1]))
        return results
    
    current = table[row][col]
    
    # try diag if possible
    if row > 0 and col > 0:
        expected = table[row - 1][col - 1] + (match if og_s1[row - 1] == og_s2[col - 1] else mismatch)
        if expected == current:
            # add diag char to current str 
            c1 = og_s1[row - 1]
            c2 = og_s2[col - 1]
            sym = "|" if c1 == c2 else "x"
            results.extend(
                backtrackAll(
                    table, 
                    row - 1, 
                    col - 1, 
                    cur_s1 + c1,
                    cur_s2 + c2,
                    cur_align + sym,
                    scores,
                    og_s1,
                    og_s2
                )
            )
    # try up gap in s2
    if row > 0:
        expected = table[row - 1][col] + gap
        if expected == current:
            results.extend(
                backtrackAll(
                    table,
                    row -1,
                    col,
                    cur_s1 + og_s1[row - 1],
                    cur_s2 + "-",
                    cur_align + "-",
                    scores,
                    og_s1,
                    og_s2
                )
                
            )
    # try left gap in s1
    if col > 0:
        expected = table[row][col - 1] + gap
        if expected == current:
            results.extend(
                backtrackAll(
                    table,
                    row,
                    col - 1,
                    cur_s1 + "-",
                    cur_s2 + og_s2[col - 1],
                    cur_align + "-",
                    scores,
                    og_s1,
                    og_s2
                )
            )
    return results

def _print_table(table: ScoreTable) -> None:
    for row in table:
        print(' '.join(f"{val:4d}" for val in row))

def main(argv: List[str]) -> None:
    if len(argv) != 6:
        print("seq1 seq2 MATCH MISMATCH GAP")
        return
    _, seq1, seq2, match_s, mismatch_s, gap_s = argv
    match = int(match_s)
    mismatch = int(mismatch_s)
    gap = int(gap_s)
    scores = (match, mismatch, gap)

    # Build NW table
    table, max_score = nw(seq1, seq2, scores)

    # Enumerate all best alignments using backtrackAll
    all_alignments = backtrackAll(table, len(seq1), len(seq2), '', '', '', scores, seq1, seq2)

    # Print results
    print(f"Alignment score: {max_score}")
    print("Possible alignments:")
    for a1, align_str, a2 in all_alignments:
        print(a1)
        print(align_str)
        print(a2)


if __name__ == "__main__":
    main(sys.argv)
