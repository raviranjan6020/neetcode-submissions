class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        # store previous number and it's count
        # Get reminder of next sum(time[i]//60 +1) and check in store
        for i in range(len(time)):
            time[i]=time[i]%60

        hashstore={}
        ans=0
        for i in range(len(time)):
            if time[i]==0:
                rem = 0
            else:
                rem = (60 - time[i]%60) 
                
            if rem in hashstore:
                ans+=hashstore[rem]
            
            if time[i] in hashstore: 
                hashstore[time[i]]+=1
            else:
                hashstore[time[i]]=1
        return ans

        
