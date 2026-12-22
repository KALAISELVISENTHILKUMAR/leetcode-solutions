class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        p=[0]
        sum=0
        for x in gain:
            sum+=x
            p.append(sum)
        return max(p)