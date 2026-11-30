class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        numsCount = Counter(nums)

        nums_sorted = sorted(numsCount, key=lambda x: numsCount[x], reverse=True)

        output = []

        for num in nums_sorted:
            output.append(num)
            if len(output) == k:
                return output

        return output 