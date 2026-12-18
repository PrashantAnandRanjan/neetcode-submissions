class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds, dt = {}, {}
        for x in s:
            if x in ds:
                ds[x]+=1
            else:
                ds[x] = 1
        
        for x in t:
            if x in dt:
                dt[x]+=1
            else:
                dt[x] = 1

        return dt == ds