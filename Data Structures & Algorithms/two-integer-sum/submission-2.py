class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i,l = 0, len(nums)
        while i < l-1:
            j=i+1
            while j < l:
                s = nums[i]+nums[j]
                if s==target:
                    return [i, j]
                j+=1
            i+=1