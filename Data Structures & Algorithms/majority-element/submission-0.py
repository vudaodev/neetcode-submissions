class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hm = {}
        
        for num in nums:
            if num not in hm: 
                hm[num] = 0
            hm[num] += 1
        
        res = nums[0]

        for num in hm:
            if hm[num] > hm[res]:
                res = num

        return res