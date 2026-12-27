class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices={}
        for i,x in enumerate(nums):
            need= target - x
            if need in indices:
                return [indices[need],i]
            indices[x]=i
