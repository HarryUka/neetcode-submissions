class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hashMap = {}


        def get_sign(inputStr):
            signs = [0] * 26

            for char in inputStr:
                pos = ord(char) - ord('a')
                signs[pos] += 1
            return tuple(signs)

        

        for word in strs:
            sign = get_sign(word)

            if sign not in hashMap:
                hashMap[sign] = []
            hashMap[sign].append(word)
        
        output = []
        for sign in hashMap:
            output.append(hashMap[sign])
        return output 





       


       


        