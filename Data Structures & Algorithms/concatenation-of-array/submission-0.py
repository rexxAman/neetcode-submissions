class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [] * 2*n
        nums1 = nums
        nums2 = nums
        for i in range(2*n):
            if i < n:
                ans.append(nums1[i])
            else:
                ans.append(nums2[i-n])

        print(ans)
        return ans