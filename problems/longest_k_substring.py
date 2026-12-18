from collections import defaultdict


def longest_k_distinct(chars: str, k: int) -> int:
    l = 0
    res = 0
    char_map = defaultdict(int)
    for r in range(len(chars)):
        char_map[chars[r]] += 1
        while len(set(char_map.keys())) > k:
            char_map[chars[l]] -= 1
            if not char_map[chars[l]]:
                del char_map[chars[l]]
            l += 1
        res = max(res, (r - l + 1))
    return res


print(longest_k_distinct("eceba", 2)) # 3
print(longest_k_distinct("aa", 1)) # 2
print(longest_k_distinct("abcabc", 3)) # 6
print(longest_k_distinct("abc", 0)) # 0
print(longest_k_distinct("", 2)) # 0
