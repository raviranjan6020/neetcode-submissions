class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # Optimal solution with Boyer-Moore Voting Algorithm 
        # time O(n) and space O(1)
        # it will be done in 2 phase
        # Phase 1 will be candidate and Phase 2 will be verification if cand1>n/3 and cand2 > n/3
        # Phase 1
        cand1=cand2=None
        count1=count2=0
        for num in nums:
            if num==cand1:
                count1+=1
            elif num==cand2:
                count2+=1
            elif count1==0:
                cand1, count1=num,1 
            elif count2==0:
                cand2, count2=num,1
            else:
                # threee way cancellation, decrease both
                count1-=1
                count2-=1
        # At the end of phase 1 we will have 2 possible candidate
        # Phase 2: validation, need to see edge case when len(nums)<2
        ans=[]
        for n in (cand1, cand2):
            if n is not None and nums.count(n)> len(nums)//3:
                ans.append(n)
        return ans
        