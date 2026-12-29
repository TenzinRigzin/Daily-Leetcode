class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        full = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            cur = dp[mask]
            if cur < 0:
                continue
            pos = mask.bit_count() + 1
            cand = full ^ mask                  # nodes not yet placed
            while cand:
                low = cand & -cand              # lowest set bit
                cand ^= low
                v = low.bit_length() - 1
                p = pre[v]
                if (p & mask) == p:             # all prerequisites placed
                    nm = mask | low
                    val = cur + score[v] * pos
                    if val > dp[nm]:
                        dp[nm] = val

        return dp[full]