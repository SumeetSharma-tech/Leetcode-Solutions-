class Solution:
    def sumEvenAfterQueries(
        self, nums: List[int], queries: List[List[int]]
    ) -> List[int]:
        S = 0
        for a in nums:
            if a % 2 == 0:
                S += a
        Ans = []
        for v, i in queries:
            if nums[i] % 2 == 0:
                S -= nums[i]
                nums[i] += v
                if nums[i] % 2 == 0:
                    S += nums[i]
            else:
                nums[i] += v
                if nums[i] % 2 == 0:
                    S += nums[i]
            Ans.append(S)
        return Ans
