class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for char in nums:
            if char in seen:
                return True
            seen.add(char)

        return False
