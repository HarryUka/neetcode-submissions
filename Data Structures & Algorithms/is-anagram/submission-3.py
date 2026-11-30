class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        

        def get_sign(inputStr):
            sign = [0] * 26

            for char in inputStr:
                pos = ord(char) - ord('a')

                sign[pos] += 1
            return tuple(sign)

        return get_sign(s) == get_sign(t)

        