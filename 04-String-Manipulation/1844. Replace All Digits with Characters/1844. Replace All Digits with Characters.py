1class Solution:
2    def replaceDigits(self, s: str) -> str:
3        s = list(s)
4
5        for i in range(1,len(s),2):
6            s[i]=chr( ord(s[i-1]) + int(s[i]) )
7        
8        res = ''.join(s)
9        return res
10
11
12        