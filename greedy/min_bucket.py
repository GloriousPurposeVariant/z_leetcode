class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        res = list(hamsters)
        for i, val in enumerate(res):
            if val != "H":
                continue
            has_left = i > 0
            has_right = i + 1 < n
            left_is_bucket = has_left and res[i - 1] == "B"
            left_is_empty = has_left and res[i - 1] == "."
            right_is_empty = has_right and res[i + 1] == "."
            if left_is_bucket:
                continue
            elif left_is_empty and right_is_empty:
                res[i + 1] = "B"
            elif left_is_empty and not right_is_empty:
                res[i - 1] = "B"
            elif not left_is_empty and right_is_empty:
                res[i + 1] = "B"
            else:
                return -1
        return sum([1 for i in res if i == "B"]) if res else -1


sol = Solution()
print(sol.minimumBuckets("H..H"))
print(sol.minimumBuckets(".H.H."))
print(sol.minimumBuckets(".HHH."))
print(sol.minimumBuckets("HH"))
print(sol.minimumBuckets("HH.HH"))
print(sol.minimumBuckets("H.H.H"))

# Input: hamsters = "H..H"
# Output: 2

# Input: hamsters = ".H.H."
# Output: 1

# Input: hamsters = ".HHH."
# Output: -1
