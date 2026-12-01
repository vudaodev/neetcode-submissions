class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = []
        num_set = set(nums1)
        for num in nums2:
            if num in num_set:
                res.append(num)
                num_set.remove(num)
        return res
        # t/c: O(n+m) where n = size of array 1 and m = size of array 2
        # s/c: O(n) where n = size of array 1