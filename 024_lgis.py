# Rosalind Problem 24: Longest Increasing Subsequence
# https://rosalind.info/problems/lgis/

from pathlib import Path
from bisect import bisect_left, bisect_right

script_dir = Path(__file__).parent

def longest_subsequence(seq, increasing=True):
    """Return a longest increasing (or decreasing) subsequence of seq."""
    if not seq:
        return []
    
    # tails[i] = smallest possible tail value of an increasing subsequence of length i+1
    # parents[j] = index of predecessor of seq[j] in the LIS ending at seq[j]
    tails_indices = []  # stores indices into seq, not values
    parents = [-1] * len(seq)
    
    for i, val in enumerate(seq):
        if increasing:
            # Find position to replace in tails (strictly increasing)
            lo, hi = 0, len(tails_indices)
            while lo < hi:
                mid = (lo + hi) // 2
                if seq[tails_indices[mid]] < val:
                    lo = mid + 1
                else:
                    hi = mid
            pos = lo
        else:
            # Strictly decreasing: reverse the comparison
            lo, hi = 0, len(tails_indices)
            while lo < hi:
                mid = (lo + hi) // 2
                if seq[tails_indices[mid]] > val:
                    lo = mid + 1
                else:
                    hi = mid
            pos = lo
        
        if pos == len(tails_indices):
            tails_indices.append(i)
        else:
            tails_indices[pos] = i
        
        if pos > 0:
            parents[i] = tails_indices[pos - 1]
    
    # Reconstruct by following parents from the last element of the longest chain
    result = []
    k = tails_indices[-1]
    while k != -1:
        result.append(seq[k])
        k = parents[k]
    return result[::-1]

with open(script_dir / "rosalind_lgis.txt") as f:
    lines = f.read().strip().split("\n")

n = int(lines[0])
permutation = list(map(int, lines[1].split()))

lis = longest_subsequence(permutation, increasing=True)
lds = longest_subsequence(permutation, increasing=False)

print(" ".join(map(str, lis)))
print(" ".join(map(str, lds)))