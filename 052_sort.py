from pathlib import Path
from collections import deque

script_dir = Path(__file__).parent

def neighbors_with_moves(state):
    n = len(state)
    for i in range(n):
        for j in range(i + 2, n + 1):
            yield state[:i] + state[i:j][::-1] + state[j:], (i + 1, j)

def sort_by_reversals(source, target):
    source = tuple(source)
    target = tuple(target)
    if source == target:
        return 0, []
    
    forward = {source: (0, None, None)}
    backward = {target: (0, None, None)}
    f_frontier = {source}
    b_frontier = {target}
    meeting = None
    
    for _ in range(10):
        new_frontier = set()
        for state in f_frontier:
            for nb, move in neighbors_with_moves(state):
                if nb in backward:
                    meeting = (nb, state, move, "forward")
                    break
                if nb not in forward:
                    forward[nb] = (forward[state][0] + 1, state, move)
                    new_frontier.add(nb)
            if meeting:
                break
        if meeting:
            break
        f_frontier = new_frontier
        
        new_frontier = set()
        for state in b_frontier:
            for nb, move in neighbors_with_moves(state):
                if nb in forward:
                    meeting = (nb, state, move, "backward")
                    break
                if nb not in backward:
                    backward[nb] = (backward[state][0] + 1, state, move)
                    new_frontier.add(nb)
            if meeting:
                break
        if meeting:
            break
        b_frontier = new_frontier
    
    meet_state, other_state, move, direction = meeting
    
    if direction == "forward":
        f_path = []
        cur = other_state
        while forward[cur][1] is not None:
            f_path.append(forward[cur][2])
            cur = forward[cur][1]
        f_path.reverse()
        f_path.append(move)
        b_path = []
        cur = meet_state
        while backward[cur][1] is not None:
            b_path.append(backward[cur][2])
            cur = backward[cur][1]
    else:
        f_path = []
        cur = meet_state
        while forward[cur][1] is not None:
            f_path.append(forward[cur][2])
            cur = forward[cur][1]
        f_path.reverse()
        b_path = [move]
        cur = other_state
        while backward[cur][1] is not None:
            b_path.append(backward[cur][2])
            cur = backward[cur][1]
    
    return len(f_path) + len(b_path), f_path + b_path

with open(script_dir / "rosalind_sort.txt") as f:
    data = [line for line in f.read().strip().split("\n") if line.strip()]

s = list(map(int, data[0].split()))
t = list(map(int, data[1].split()))

dist, moves = sort_by_reversals(s, t)
print(dist)
for i, j in moves:
    print(i, j)