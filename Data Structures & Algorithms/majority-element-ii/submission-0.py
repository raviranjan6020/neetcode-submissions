class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # brute store all count is hashmap 
        # return if greater than n/3
        n=len(nums)
        hashcount={}
        for num in nums:
            if num in hashcount:
                hashcount[num]+=1
            else:
                hashcount[num]=1
        ans=[]
        for key, val in hashcount.items():
            if val>n//3:
                ans.append(key)
        return ans
        