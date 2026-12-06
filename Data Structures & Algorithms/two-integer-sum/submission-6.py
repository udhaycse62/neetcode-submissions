class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        indmap = {}

        for i, n in enumerate(nums):
            diff = target - n

            if diff in indmap:
                return [indmap[diff],i]
            else:
                indmap[n]=i
        return []




        