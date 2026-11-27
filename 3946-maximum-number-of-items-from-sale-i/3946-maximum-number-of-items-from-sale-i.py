class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        freq = Counter(f for f, _ in items)
        dp = [0] + [-1]*budget
        for f, p in items:
            val = sum(freq[m] for m in range(f, max(freq)+1, f))
            for c in range(budget, p-1, -1):
                if dp[c-p] != -1 and dp[c-p]+val >dp[c]:
                    dp[c] = dp[c-p] + val
        m = min(p for _, p in items)
        return max(v + (budget-c)//m for c, v in enumerate(dp) if v!=-1)