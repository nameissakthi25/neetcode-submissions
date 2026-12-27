class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        pre=set()
        for i in range(len(nums)):
            if nums[i] in pre:
                return True
            pre.add(nums[i])
        return False
        