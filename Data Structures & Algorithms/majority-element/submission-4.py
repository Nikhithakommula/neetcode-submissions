class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            
            c=0
            for j in range(len(nums)):
                if nums[i]==nums[j]:
                    c+=1
            if c > len(nums)//2:
                return nums[i]
        