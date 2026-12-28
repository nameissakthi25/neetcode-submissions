class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        results=[[] for _ in range(len(nums)+1)]

        for num in nums:
            count[num]=count.get(num,0)+1
        for num,freq in count.items():
            results[freq].append(num)
        frequency=[]
        for i in range(len(results)-1,0,-1):
            for num in results[i]:
                frequency.append(num)
            if len(frequency)==k:
                return frequency
