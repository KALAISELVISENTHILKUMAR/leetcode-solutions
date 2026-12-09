
class Solution(object):
    def compress(self, chars):
        i = 0
        write = 0

        while i < len(chars):
            current = chars[i]
            count = 0

            while i < len(chars) and chars[i] == current:
                count += 1
                i += 1

            chars[write] = current
            write += 1

            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1

        return write
