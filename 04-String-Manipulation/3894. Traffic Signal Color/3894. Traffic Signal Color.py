1class Solution:
2    def trafficSignal(self, timer: int) -> str:
3        if timer == 0 :
4            return Green
5        elif timer == 30 :
6            return Orange
7        elif 30 < timer <= 90 :
8            return Red
9        else:
10            return Invalid