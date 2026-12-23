# 443. String Compression
class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        if n <= 1:
            return n
        write = 0
        count = 0
        now_char = chars[0]
        for char in chars:
            if char != now_char:
                chars[write] = now_char
                if count > 1:
                    for num in str(count):
                        write += 1
                        chars[write] = num
                now_char = char
                count = 1
                write += 1
                continue
            count += 1
        chars[write] = now_char
        if count > 1:
            for num in str(count):
                write += 1
                chars[write] = num
        return write + 1

sol = Solution()
print(sol.compress(["a", "a", "b", "b", "c", "c", "c"]))
print(sol.compress(["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]))
                