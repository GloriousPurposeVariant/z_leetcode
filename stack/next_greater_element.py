from collections import defaultdict


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # res = []
        # for i in range(len(nums1)):
        #     for j in range(len(nums2)):
        #         if nums1[i] == nums2[j]:
        #             target = j + 1
        #             n = -1
        #             while target < len(nums2):
        #                 if nums2[target] <= nums1[i]:
        #                     target += 1
        #                     continue
        #                 elif nums2[target] > nums1[i]:
        #                     n = nums2[target]
        #                     break
        #             res.append(n)
        # return res
        stack = []
        hash_map = defaultdict(int)
        for num in nums2:
            while stack and num > stack[-1]:
                hash_map[stack[-1]] = num
                stack.pop()
            else:
                stack.append(num)

        res = []
        for num in nums1:
            res.append(hash_map.get(num, -1))
        return res


sol = Solution()
print(sol.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]))  # [-1,3,-1]
print(sol.nextGreaterElement([2, 4], [1, 2, 3, 4]))  # [3,-1]
