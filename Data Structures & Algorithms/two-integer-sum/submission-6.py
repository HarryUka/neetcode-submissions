class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        hashMap = {}

        for i , num in enumerate(nums):
            cum = target - num 
            if cum in hashMap:
                return [hashMap[cum],i]

            hashMap[num] = i

        return []


        