class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            if num in count:
                count[num]+=1
            elif len(count)<2:
                count[num]=1
            else:
                new_count= defaultdict(int)
                for k in count:
                    count[k]-=1
                    if count[k]>0:
                        new_count[k]=count[k]
                count=new_count
        ans=[]
        for key in count:
            if nums.count(key)> len(nums)//3:
                ans.append(key)
        return ans


                
        