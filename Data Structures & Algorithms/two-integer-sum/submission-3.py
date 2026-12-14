class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 2 pointer 2 sum
        hashsum={}
        for i in range(len(nums)):
            seen=target-nums[i]
            if seen in hashsum:
                return [hashsum[seen], i]
            hashsum[nums[i]]=i
            
        