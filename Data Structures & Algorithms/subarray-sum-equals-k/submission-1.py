class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        total=0
        seen={0:1}
        for n in nums:
            total+=n
            if (total-k) in seen:
                count+=seen[total-k]
            if total in seen:
                seen[total]+=1
            else: 
                seen[total]=1 
        return count       