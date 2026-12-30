1class Solution:
2    def kthDistinct(self, arr: list[str], k: int) -> str:
3        n = len(arr)
4        seen={}
5        for val in arr:
6            if val not in seen :
7                seen[val] = 1
8            else:
9                seen[val] +=1
10            
11        dist = []
12        for key,value in seen.items():
13            if value == 1:
14                dist.append(key)
15            
16        if len(dist) < k:
17            return 
18
19        return dist[k-1]
20
21            
22            
23
24            
25        
26
27
28