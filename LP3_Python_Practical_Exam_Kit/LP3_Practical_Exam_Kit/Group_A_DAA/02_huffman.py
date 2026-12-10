"""Assignment 2: Huffman encoding using a greedy min-heap."""
import heapq
from collections import Counter
from itertools import count

class Node:
    def __init__(self, char=None, left=None, right=None):
        self.char, self.left, self.right = char, left, right

def build_codes(text):
    if not text: return {}, None
    freq = Counter(text); serial = count()
    heap = [(f, next(serial), Node(ch)) for ch, f in freq.items()]
    heapq.heapify(heap)
    if len(heap) == 1:
        node = heap[0][2]
        return {node.char: "0"}, node
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, next(serial), Node(None, left, right)))
    root = heap[0][2]; codes = {}
    def walk(node, prefix):
        if node.char is not None: codes[node.char] = prefix or "0"; return
        walk(node.left, prefix + "0"); walk(node.right, prefix + "1")
    walk(root, "")
    return codes, root

def encode(text, codes): return "".join(codes[ch] for ch in text)

def decode(bits, root):
    if root is None: return ""
    if root.char is not None: return root.char * len(bits)
    result, node = [], root
    for bit in bits:
        node = node.left if bit == "0" else node.right
        if node.char is not None: result.append(node.char); node = root
    return "".join(result)

if __name__ == "__main__":
    message = input("Enter message: ")
    codes, tree = build_codes(message)
    encoded = encode(message, codes)
    print("Character frequencies and codes:")
    for ch in sorted(codes): print(repr(ch), message.count(ch), codes[ch])
    print("Encoded bits:", encoded)
    print("Original bits (8-bit characters):", len(message) * 8)
    print("Encoded bits:", len(encoded))
    print("Decoded message:", decode(encoded, tree))
    print("Complexity: O(k log k) tree construction, where k is number of distinct characters.")
