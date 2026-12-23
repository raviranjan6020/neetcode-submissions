class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashstore={}
        for i in range(len(nums)):
            num2=target-nums[i]
            if num2 in hashstore:
                return [hashstore[num2], i]
            hashstore[nums[i]]=i
        
        