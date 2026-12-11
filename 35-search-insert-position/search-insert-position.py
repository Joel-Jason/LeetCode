class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n=len(nums)
        l=0
        r=n-1
        ans=-1
        while l<=r:
            m=(l+r)//2
            if target==nums[m]:
                ans=m
                break
            elif target<nums[m]:
                r=m-1
            else:
                l=m+1
        if ans==-1:
            if target<nums[m]:
                ans=m
            else:
                ans=m+1
        return ans