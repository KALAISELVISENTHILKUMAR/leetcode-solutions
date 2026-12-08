class Solution(object):
    def toHex(self, num):
        if num == 0:
            return "0"

        hex_chars = "0123456789abcdef"
        n = num & 0xFFFFFFFF
        result = []

        while n > 0:
            result.append(hex_chars[n & 0xF])
            n >>= 4

        return "".join(reversed(result))