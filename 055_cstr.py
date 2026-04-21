from pathlib import Path
import re

script_dir = Path(__file__).parent

def parse_newick(s):
    s = s.rstrip(";")
    tokens = re.findall(r'[(),]|[A-Za-z0-9_]+', s)
    
    def parse(i):
        if tokens[i] == "(":
            children = []
            i += 1
            while True:
                child, i = parse(i)
                children.append(child)
                if tokens[i] == ",":
                    i += 1
                elif tokens[i] == ")":
                    i += 1
                    break
            name = ""
            if i < len(tokens) and tokens[i] not in "(),":
                name = tokens[i]
                i += 1
            return {"name": name, "children": children}, i
        else:
            return {"name": tokens[i], "children": []}, i + 1
    
    tree, _ = parse(0)
    return tree

def leaves(node):
    if not node["children"]:
        return [node["name"]]
    result = []
    for c in node["children"]:
        result.extend(leaves(c))
    return result

def internal_splits(node, all_leaves, results):
    if not node["children"]:
        return
    node_leaves = set(leaves(node))
    if 1 < len(node_leaves) < len(all_leaves) - 1:
        row = "".join("1" if l in node_leaves else "0" for l in all_leaves)
        results.append(row)
    for c in node["children"]:
        internal_splits(c, all_leaves, results)

with open(script_dir / "rosalind_ctbl.txt") as f:
    newick = f.read().strip()

tree = parse_newick(newick)
all_leaves = sorted(leaves(tree))

results = []
for child in tree["children"]:
    internal_splits(child, all_leaves, results)

for r in results:
    print(r)