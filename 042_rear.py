from pathlib import Path
from collections import deque

script_dir = Path(__file__).parent

def neighbors(state):
    n = len(state)
    for i in range(n):
        for j in range(i + 2, n + 1):
            yield state[:i] + state[i:j][::-1] + state[j:]

def reversal_distance(source, target):
    source = tuple(source)
    target = tuple(target)
    if source == target:
        return 0
    
    forward = {source: 0}
    backward = {target: 0}
    f_frontier = {source}
    b_frontier = {target}
    
    for _ in range(10):
        new_frontier = set()
        for state in f_frontier:
            for nb in neighbors(state):
                if nb in backward:
                    return forward[state] + 1 + backward[nb]
                if nb not in forward:
                    forward[nb] = forward[state] + 1
                    new_frontier.add(nb)
        f_frontier = new_frontier
        
        new_frontier = set()
        for state in b_frontier:
            for nb in neighbors(state):
                if nb in forward:
                    return backward[state] + 1 + forward[nb]
                if nb not in backward:
                    backward[nb] = backward[state] + 1
                    new_frontier.add(nb)
        b_frontier = new_frontier
    
    return -1

with open(script_dir / "rosalind_rear.txt") as f:
    data = [line for line in f.read().strip().split("\n") if line.strip()]

pairs = [(list(map(int, data[i].split())), list(map(int, data[i+1].split()))) 
         for i in range(0, len(data), 2)]

results = [str(reversal_distance(s, t)) for s, t in pairs]
print(" ".join(results))