class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        Ans = []
        N = len(firstList)

        for x, y in secondList:
            for a, b in firstList:

                if b < x:
                    continue

                if a > y:
                    break

                Ans.append([max(a, x), min(b, y)])

        return Ans
