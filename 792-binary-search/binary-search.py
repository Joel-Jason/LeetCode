class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n=len(nums)
        l=0
        r=n-1
        ans=-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                ans=m
                break
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        return ans