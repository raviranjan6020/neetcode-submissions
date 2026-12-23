class Solution:

    def shipWithinDays(self, weights: List[int], days: int) -> int:

        def helperFit(maxload):
            currload=0
            currd=0
            for w in weights:
                currload+=w
                if currload>maxload:
                    currd+=1
                    currload=w
            return currd+1
        
        left, right = max(weights), sum(weights)+1
        #   Binary search
        ans=0
        while left<=right:
            curr = left + (right-left)//2
            currd = helperFit(curr)
            if currd<=days:
                ans=curr
                right=curr-1
            else:
                left=curr+1
        return ans
            




        