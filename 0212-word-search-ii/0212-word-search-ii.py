class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for w in words:
            node = root
            for ch in w:
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.word = w

        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r: int, c: int, parent: TrieNode) -> None:
            ch = board[r][c]
            curr = parent.children.get(ch)
            if not curr:
                return

            if curr.word is not None:
                res.append(curr.word)
                curr.word = None

            board[r][c] = "#"

            if r > 0 and board[r - 1][c] in curr.children:
                dfs(r - 1, c, curr)
            if r + 1 < rows and board[r + 1][c] in curr.children:
                dfs(r + 1, c, curr)
            if c > 0 and board[r][c - 1] in curr.children:
                dfs(r, c - 1, curr)
            if c + 1 < cols and board[r][c + 1] in curr.children:
                dfs(r, c + 1, curr)

            board[r][c] = ch

            if not curr.children:
                del parent.children[ch]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return res