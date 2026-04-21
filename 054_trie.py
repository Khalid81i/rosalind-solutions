from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_trie.txt") as f:
    words = f.read().strip().split("\n")

trie = {1: {}}
next_node = 2
edges = []

for word in words:
    current = 1
    for ch in word:
        if ch in trie[current]:
            current = trie[current][ch]
        else:
            trie[current][ch] = next_node
            trie[next_node] = {}
            edges.append((current, next_node, ch))
            current = next_node
            next_node += 1

for a, b, ch in edges:
    print(a, b, ch)