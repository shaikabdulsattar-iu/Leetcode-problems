class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        res = 0
        for p1, p2 in pairwise(points):
            a1, b1 = p1
            a2, b2 = p2

            x_diff = abs(a1 - a2)
            y_diff = abs(b1 - b2)

            res += max(x_diff, y_diff)

        return res