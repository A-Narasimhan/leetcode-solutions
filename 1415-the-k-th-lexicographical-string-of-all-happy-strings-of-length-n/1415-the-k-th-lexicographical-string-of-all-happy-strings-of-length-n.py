class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        self.count = 0
        self.ans = ""

        def backtrack(curr: list[str]):
            if self.ans:
                return
            if len(curr) == n:
                self.count += 1
                if self.count == k:
                    self.ans = "".join(curr)
                return
            for ch in ("a","b","c"):
                if not curr or curr[-1] != ch:
                    curr.append(ch)
                    backtrack(curr)
                    curr.pop()
        backtrack([])
        return self.ans