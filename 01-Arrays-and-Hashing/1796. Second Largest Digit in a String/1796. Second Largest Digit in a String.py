1class Solution:
2    def secondHighest(self, s: str) -> int:
3        dig=set()
4        for i in s:
5            if i in '0123456789':
6                dig.add(int(i))
7        
8        if len(dig) < 2:
9            return -1
10        dig.remove(max(dig))
11        return max(dig)
12
13        