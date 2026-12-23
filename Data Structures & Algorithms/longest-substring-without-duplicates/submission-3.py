class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r=0,0
        ans=0
        hashset=set()
        while r<len(s):
            if s[r] in hashset:
                # contract and remove s[r] from hashset
                while s[r] in hashset:
                    hashset.remove(s[l])
                    l+=1
            hashset.add(s[r])
            r+=1
            ans=max(ans,r-l)
        return ans

