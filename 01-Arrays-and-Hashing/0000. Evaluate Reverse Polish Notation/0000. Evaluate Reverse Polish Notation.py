1class Solution:
2    def evalRPN(self, tokens: list[str]) -> int:
3        n=len(tokens)
4        eqn = []
5        for i in range(n):
6            if tokens[i] not in +-*/:
7                eqn.append(int(tokens[i]))
8            else:
9                b = eqn.pop()
10                a = eqn.pop()
11
12                if tokens[i] == +:
13                    eqn.append(a + b)
14
15                elif tokens[i] == -:
16                    eqn.append(a - b)
17
18                elif tokens[i] == *:
19                    eqn.append(a * b)
20
21                elif tokens[i] == /:
22                    eqn.append(int(a / b))
23                
24        return eqn[0]
25
26
27        