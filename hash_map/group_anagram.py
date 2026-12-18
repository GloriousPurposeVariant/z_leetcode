class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hash_map = {}
        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word in hash_map:
                hash_map[sorted_word].append(word)
            else:
                hash_map[sorted_word] = [word]
        return list(hash_map.values())

sol = Solution()
print(sol.groupAnagrams(
    ["eat", "tea", "tan", "ate", "nat", "bat"]))  # [["bat"],["nat","tan"],["ate","eat","tea"]]
print(sol.groupAnagrams([""]))  # [[""]]
print(sol.groupAnagrams(["a"]))  # [["a"]]
