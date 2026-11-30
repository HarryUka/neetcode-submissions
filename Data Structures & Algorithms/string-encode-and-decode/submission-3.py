class Solution:

    def encode(self, strs: List[str]) -> str:

        code = ""
        for word in strs:
            code += str(len(word)) + "#"+ word 
        return code 

    def decode(self, s: str) -> List[str]:
        output = []

        i = 0 
        while i < len(s):
            j = i 
            while s[j] != "#":
                j += 1
            lenght = int(s[i:j])
            output.append(s[j + 1 : j + 1 + lenght])
            i = j + 1 + lenght 
        return output