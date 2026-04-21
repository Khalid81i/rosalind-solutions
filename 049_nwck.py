from pathlib import Path
import re

script_dir = Path(__file__).parent

def parse_newick(s):
    tree = {}
    stack = []
    current = None
    i = 0
    node_id = 0
    
    def new_node(name=""):
        nonlocal node_id
        nid = f"_n{node_id}" if not name else name
        node_id += 1
        tree[nid] = {"parent": None, "name": name}
        return nid
    
    while i < len(s):
        c = s[i]
        if c == "(":
            node = new_node()
            if stack:
                tree[node]["parent"] = stack[-1]
            stack.append(node)
            i += 1
        elif c == ")":
            i += 1
            name = ""
            while i < len(s) and s[i] not in ",();":
                name += s[i]
                i += 1
            parent_node = stack.pop()
            if name:
                tree[name] = tree.pop(parent_node)
                for nid in tree:
                    if tree[nid]["parent"] == parent_node:
                        tree[nid]["parent"] = name
        elif c == ",":
            i += 1
        elif c == ";":
            i += 1
        else:
            name = ""
            while i < len(s) and s[i] not in ",();":
                name += s[i]
                i += 1
            node = new_node(name)
            if stack:
                tree[node]["parent"] = stack[-1]
    return tree

def distance(tree, a, b):
    path_a = []
    cur = a
    while cur is not None:
        path_a.append(cur)
        cur = tree[cur]["parent"]
    
    path_b = []
    cur = b
    while cur is not None:
        path_b.append(cur)
        cur = tree[cur]["parent"]
    
    set_a = set(path_a)
    for i, node in enumerate(path_b):
        if node in set_a:
            j = path_a.index(node)
            return i + j
    return -1

with open(script_dir / "rosalind_nwck.txt") as f:
    data = f.read().strip().split("\n")

results = []
for i in range(0, len(data), 3):
    tree = parse_newick(data[i])
    a, b = data[i+1].split()
    results.append(str(distance(tree, a, b)))

print(" ".join(results))