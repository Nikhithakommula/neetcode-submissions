class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candi=None
        c=0
        for num in nums:
            if c==0:
                candi=num
            if num==candi:
                c+=1
            else:
                c-=1
        return candi