from collections import deque


class TrieNode:
    def __init__(self):
        self.children = [None] * 4
        self.endCnt = 0
        self.fail = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, string) -> None:
        node = self.root

        for ch in string:
            idx = "ACGT".index(ch)
            if not node.children[idx]:
                node.children[idx] = TrieNode()
            node = node.children[idx]

        node.endCnt += 1

    def makeTable(self) -> None:
        queue = deque()
        self.root.fail = self.root

        for child in self.root.children:
            if not child:
                continue
            child.fail = self.root
            queue.append(child)

        while queue:
            curr = queue.popleft()

            for idx in range(4):
                nxt = curr.children[idx]
                if not nxt:
                    continue

                dest = curr.fail
                while dest != self.root and not dest.children[idx]:
                    dest = dest.fail

                if dest.children[idx]:
                    nxt.fail = dest.children[idx]
                else:
                    nxt.fail = self.root

                if nxt.fail.endCnt:
                    nxt.endCnt += nxt.fail.endCnt

                queue.append(nxt)

    def check(self, string) -> int:
        node = self.root
        cnt = 0

        for ch in string:
            idx = "ACGT".index(ch)

            while node != self.root and not node.children[idx]:
                node = node.fail

            if node.children[idx]:
                node = node.children[idx]

            if node.endCnt:
                cnt += node.endCnt

        return cnt
