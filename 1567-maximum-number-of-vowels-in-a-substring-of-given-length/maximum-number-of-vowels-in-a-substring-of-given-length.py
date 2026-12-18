class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        vowels = set("aeiou")

        count = 0

        # Calculate vowels in the first window
        for i in range(k):
            if s[i] in vowels:
                count += 1

        m = count

        # Slide the window
        for i in range(k, len(s)):

            # Remove outgoing character
            if s[i-k] in vowels:
                count -= 1

            # Add incoming character
            if s[i] in vowels:
                count += 1

            # Update maximum
            m = max(m, count)

        return m