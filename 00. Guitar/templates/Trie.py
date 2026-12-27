class TrieNode:
    def __init__(self):
        self.children = [None] * 26


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, string) -> None:
        node = self.root

        for ch in string:
            idx = ord(ch) - ord("a")
            if not node.children[idx]:
                node.children[idx] = TrieNode()
            node = node.children[idx]

    def check(self, string) -> bool:
        node = self.root

        for ch in string:
            idx = ord(ch) - ord("a")
            if not node.children[idx]:
                return False
            node = node.children[idx]
        else:
            return True
