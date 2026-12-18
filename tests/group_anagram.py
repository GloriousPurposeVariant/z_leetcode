from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            anagram[key].append(word)

        return list(anagram.values())

sol = Solution()
print(sol.groupAnagrams(
    ["eat", "tea", "tan", "ate", "nat", "bat"]))  # [["bat"],["nat","tan"],["ate","eat","tea"]]
print(sol.groupAnagrams([""]))  # [[""]]
print(sol.groupAnagrams(["a"]))  # [["a"]]
