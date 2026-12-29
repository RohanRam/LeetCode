1class Solution:
2    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
3        need = [0] * n
4
5        for u, v in edges:
6            need[v] |= (1 << u)
7        
8        dp = [-1] * (1 << n)
9        dp[0] = 0
10
11        for mask in range(1 << n):
12
13            if dp[mask] == -1:
14                continue
15
16            # Position of the next node
17            pos = mask.bit_count() + 1
18
19            for i in range(n):
20
21                # Skip already processed nodes
22                if mask & (1 << i):
23                    continue
24
25                # Check whether all prerequisites are processed
26                if (mask & need[i]) == need[i]:
27
28                    new_mask = mask | (1 << i)
29
30                    profit = dp[mask] + score[i] * pos
31
32                    dp[new_mask] = max(
33                        dp[new_mask],
34                        profit
35                    )
36
37        return dp[(1 << n) - 1]
38